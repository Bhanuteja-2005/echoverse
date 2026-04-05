from rag import get_context
from memory import add_to_memory
from sentiment import analyze_mood
from emotion_mapper import map_emotion_to_style

from agents.plot_agent import generate_plot
from agents.dialogue_agent import generate_dialogue
from agents.composer_agent import compose_chapter
from agents.critic_agent import critique
from agents.choice_agent import generate_choices

MAX_ITERATIONS = 3  # Critic loop retries


def generate_story(profile, chapter=1, user_choice=None):
    sentiment = analyze_mood(profile.mood)
    style = map_emotion_to_style(sentiment)

    query = f"{profile.name} story {profile.mood} choice {user_choice}"
    context = get_context(query)

    # --- Critic feedback loop (now actually wired up) ---
    plot = generate_plot(profile, context, style, chapter)
    dialogue = generate_dialogue(plot, style)

    feedback = critique(plot, dialogue, context)
    iterations = 0

    while "APPROVED" not in feedback and iterations < MAX_ITERATIONS:
        # Regenerate plot/dialogue using critic feedback as extra context
        improved_context = context + f"\n\nCRITIC NOTES:\n{feedback}"
        plot = generate_plot(profile, improved_context, style, chapter)
        dialogue = generate_dialogue(plot, style)
        feedback = critique(plot, dialogue, improved_context)
        iterations += 1

    # Compose final chapter
    final_story = compose_chapter(profile, plot, dialogue, context, style, chapter)

    # Generate branching choices
    choices = generate_choices(final_story, style)

    # Persist to memory (survives restarts)
    add_to_memory(
        final_story,
        {
            "chapter": chapter,
            "choice": user_choice,
            "emotion": sentiment["label"],
            "critic_iterations": iterations,
            "approved": "APPROVED" in feedback,
        }
    )

    return final_story, choices, {
        "sentiment": sentiment,
        "style": style,
        "critic_iterations": iterations,
        "approved": "APPROVED" in feedback,
    }
