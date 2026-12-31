"""Helper script to generate the 5 required test pairs in tests/."""

import os

os.makedirs("tests", exist_ok=True)

base_ai_text = (
    "Artificial intelligence is transforming modern education in many remarkable ways. "
    "Universities around the world are adopting intelligent tutoring systems to support students during their studies. "
    "These software platforms analyze learning patterns and provide personalized feedback for every individual learner. "
    "Teachers also benefit from automated grading tools that save valuable hours each academic semester. "
    "When routine administrative tasks are handled by algorithms, instructors can dedicate more energy to creative discussions in the classroom. "
    "Furthermore, natural language processing enables computers to evaluate written essays and detect potential plagiarism with high accuracy. "
    "Students who struggle with complex topics can interact with virtual assistants at any hour of the day. "
    "However, researchers emphasize that technology should complement human mentorship rather than replace dedicated educators completely. "
    "Ethical considerations such as data privacy, algorithmic fairness, and academic integrity must remain central priorities for institutions. "
    "By balancing innovation with thoughtful supervision, schools can prepare future graduates for a rapidly evolving digital economy. "
    "Ultimately, responsible adoption of machine learning empowers both learners and teachers to achieve stronger academic outcomes."
)

# T2: Word forms changed (plural/singular, verb tenses, gerunds)
t2_b_text = (
    "Artificial intelligence transformed modern educations in many remarkable ways. "
    "A university around the world adopted intelligent tutoring system to supported student during their study. "
    "This software platform analyzes learning pattern and provides personalized feedbacks for every individual learners. "
    "A teacher also benefits from automated grade tool that saves valuable hour each academic semesters. "
    "When routine administrative task is handled by algorithm, an instructor can dedicated more energies to creative discussion in the classrooms. "
    "Furthermore, natural language process enabled computer to evaluates written essay and detects potential plagiarisms with high accuracies. "
    "A student who struggles with complex topic can interacted with virtual assistant at any hours of the days. "
    "However, a researcher emphasizes that technologies should complemented human mentorships rather than replaced dedicated educator completely. "
    "Ethical consideration such as data privacies, algorithmic fairness, and academic integrities must remained central priority for an institution. "
    "By balanced innovations with thoughtful supervisions, a school can prepared future graduate for a rapidly evolved digital economies. "
    "Ultimately, responsible adoptions of machine learn empower both learner and teacher to achieved stronger academic outcome."
)

# T3: Same sentences in a different order
sentences = [s.strip() + "." for s in base_ai_text.split(".") if s.strip()]
reordered_sentences = sentences[6:] + sentences[:6]
t3_b_text = " ".join(reordered_sentences)

# T4: First half copied, second half completely new
half_index = len(sentences) // 2
t4_b_text = " ".join(sentences[:half_index]) + " " + (
    "Meanwhile, renewable energy infrastructure has expanded dramatically across coastal and desert regions worldwide. "
    "Solar panel arrays convert sunlight directly into clean electricity without producing harmful greenhouse gas emissions. "
    "Modern wind turbines operate efficiently in offshore environments where steady gusts blow throughout the year. "
    "Grid engineers are developing large lithium battery facilities to store surplus power for cloudy nights. "
    "Governments encourage households to install rooftop collectors through financial incentives and lower utility tariffs. "
    "As battery storage becomes more affordable, electric vehicles are steadily replacing traditional gasoline cars in major cities."
)

# T5: Completely unrelated topic (marine biology)
t5_b_text = (
    "Coral reefs represent some of the most biologically diverse ecosystems beneath the ocean surface. "
    "Thousands of tropical fish species rely on intricate calcium carbonate structures for shelter, breeding, and nourishment. "
    "Symbiotic algae living inside coral tissues perform photosynthesis and supply essential nutrients that give reefs vibrant colors. "
    "Unfortunately, rising sea temperatures trigger coral bleaching events that threaten the survival of these underwater habitats. "
    "Marine biologists conduct regular diving surveys to monitor reef recovery and document shifting biodiversity patterns over time. "
    "Conservation organizations also establish protected marine reserves where commercial fishing and anchoring are strictly prohibited. "
    "In addition, coastal communities participate in coral gardening programs by cultivating small fragments inside underwater nurseries. "
    "Once the young colonies mature, divers transplant them onto damaged reef sections to accelerate natural regeneration. "
    "Reducing plastic pollution and limiting chemical runoff from nearby farms further improves water clarity and overall ecosystem health. "
    "Long-term preservation of the oceans requires coordinated international policy alongside sustained scientific research and public awareness. "
    "Every small effort to protect marine life contributes directly to the resilience of our planet for future generations."
)

files = {
    "tests/t1_a.txt": base_ai_text,
    "tests/t1_b.txt": base_ai_text,
    "tests/t2_a.txt": base_ai_text,
    "tests/t2_b.txt": t2_b_text,
    "tests/t3_a.txt": base_ai_text,
    "tests/t3_b.txt": t3_b_text,
    "tests/t4_a.txt": base_ai_text,
    "tests/t4_b.txt": t4_b_text,
    "tests/t5_a.txt": base_ai_text,
    "tests/t5_b.txt": t5_b_text,
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {path} ({len(content.split())} words)")
