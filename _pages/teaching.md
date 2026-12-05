---
layout: page
title: teaching
description:
permalink: /teaching/
nav: true
nav_order: 4
---

<style>
.teaching-timeline {
  margin-top: 1.5rem;

  /* Light mode defaults */
  --teaching-border: #e5e5e5;
  --teaching-text: #222;
  --teaching-muted: #666;
  --teaching-strong: #111;

  --teaching-period-bg: #f5f5f5;
  --teaching-period-text: #222;

  --teaching-tag-bg: #fafafa;
  --teaching-tag-border: #e2e2e2;
  --teaching-tag-text: #222;

  --teaching-type-bg: #eeeeee;
  --teaching-type-text: #555;
  --teaching-type-border: #e2e2e2;
}

/* Dark mode */
html[data-theme="dark"] .teaching-timeline,
body[data-theme="dark"] .teaching-timeline,
[data-bs-theme="dark"] .teaching-timeline,
html.dark .teaching-timeline,
body.dark .teaching-timeline {
  --teaching-border: #444;
  --teaching-text: #f2f2f2;
  --teaching-muted: #cfcfcf;
  --teaching-strong: #ffffff;

  --teaching-period-bg: #f1f1f1;
  --teaching-period-text: #111;

  --teaching-tag-bg: #252525;
  --teaching-tag-border: #4a4a4a;
  --teaching-tag-text: #f2f2f2;

  --teaching-type-bg: #e9e9e9;
  --teaching-type-text: #111;
  --teaching-type-border: #d7d7d7;
}

.teaching-entry {
  display: grid;
  grid-template-columns: 130px 1fr;
  gap: 1.75rem;
  padding: 1.5rem 0;
  border-bottom: 1px solid var(--teaching-border);
}

.teaching-period {
  font-weight: 700;
  color: var(--teaching-period-text);
  background: var(--teaching-period-bg);
  border-radius: 999px;
  padding: 0.35rem 0.75rem;
  height: fit-content;
  text-align: center;
  font-size: 0.95rem;
}

.teaching-content h4 {
  margin-top: 0;
  margin-bottom: 0.6rem;
  font-size: 1.35rem;
  color: var(--teaching-text);
}

.teaching-content p {
  margin-bottom: 0.45rem;
  color: var(--teaching-text);
}

.teaching-content strong {
  color: var(--teaching-strong);
}

.course-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin: 0.35rem 0 0.9rem 0;
}

.course-tags > span {
  display: inline-flex;
  align-items: center;
  padding: 0.28rem 0.65rem;
  border: 1px solid var(--teaching-tag-border);
  border-radius: 999px;
  background: var(--teaching-tag-bg);
  color: var(--teaching-tag-text);
  font-size: 0.92rem;
  line-height: 1.35;
}

.course-tags > span .course-type {
  display: inline-block;
  margin-right: 0.38rem;
  padding: 0.05rem 0.34rem;
  border: 1px solid var(--teaching-type-border);
  border-radius: 999px;
  background: var(--teaching-type-bg);
  color: var(--teaching-type-text);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.02em;
  vertical-align: middle;
}

.course-tags > span .course-term {
  display: inline-block;
  margin-left: 0.32rem;
  padding: 0.05rem 0.34rem;
  border: 1px solid #c8d6e5;
  border-radius: 999px;
  background: #eef5fb;
  color: #284b63;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  vertical-align: middle;
}

.course-tags > span .course-term--pending {
  border-color: var(--teaching-tag-border);
  background: transparent;
  color: var(--teaching-muted);
  font-weight: 600;
}

html[data-theme="dark"] .course-tags > span .course-term,
body[data-theme="dark"] .course-tags > span .course-term,
[data-bs-theme="dark"] .course-tags > span .course-term,
html.dark .course-tags > span .course-term,
body.dark .course-tags > span .course-term {
  border-color: #5b7892;
  background: #1e3446;
  color: #d7ecff;
}

.course-note {
  margin-top: -0.3rem;
  margin-bottom: 0.9rem;
  font-size: 0.92rem;
  color: var(--teaching-muted);
}

.competence-field-bubble {
  display: inline-flex;
  flex-direction: column;
  gap: 0.08rem;
  margin: 0.65rem 0 0.45rem 0;
  padding: 0.42rem 0.85rem;
  border: 1px solid var(--teaching-tag-border);
  border-radius: 999px;
  background: var(--teaching-tag-bg);
  color: var(--teaching-tag-text);
  line-height: 1.25;
}

.competence-field-bubble .competence-field-label {
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  text-transform: uppercase;
  color: var(--teaching-muted);
}

.competence-field-bubble .competence-field-name {
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--teaching-strong);
}

.course-legend {
  margin-top: 1.25rem;
  font-size: 0.9rem;
  color: var(--teaching-muted);
}

.figure-note {
  margin-top: -0.75rem;
  margin-bottom: 1.25rem;
  font-size: 0.9rem;
  color: var(--teaching-muted);
}


.teaching-photo-grid img {
  width: 100%;
  height: 230px;
  object-fit: cover;
  object-position: center;
}

.teaching-photo-grid .figure,
.teaching-photo-grid figure {
  margin-bottom: 0;
}

.teaching-photo-grid--wide img {
  height: 260px;
}

.teaching-photo-document img {
  width: 100%;
  height: auto;
  max-height: none;
  object-fit: contain;
  object-position: center;
}

.teaching-photo-document .figure,
.teaching-photo-document figure {
  margin-bottom: 0;
}

.teaching-photo-document--crop-top img {
  width: 100%;
  height: 430px;
  object-fit: cover;
  object-position: center top;
}

.teaching-photo-document--crop-center img {
  width: 100%;
  height: 430px;
  object-fit: cover;
  object-position: center center;
}

.teaching-photo-document--gg-group img {
  width: 100%;
  height: 430px;
  object-fit: cover;
  object-position: center center;
}

.participant-feedback {
  position: relative;
  margin: 1.2rem 0 1.5rem 0;
  padding: 1.15rem 1.25rem;
  border: 1px solid var(--teaching-tag-border);
  border-left: 4px solid var(--teaching-border);
  background:
    linear-gradient(135deg, transparent 10px, var(--teaching-tag-bg) 0) top left,
    linear-gradient(225deg, transparent 10px, var(--teaching-tag-bg) 0) top right,
    linear-gradient(315deg, transparent 10px, var(--teaching-tag-bg) 0) bottom right,
    linear-gradient(45deg, transparent 10px, var(--teaching-tag-bg) 0) bottom left;
  background-size: 50% 50%;
  background-repeat: no-repeat;
  color: var(--teaching-text);
  box-shadow: 0 0.2rem 0.55rem rgba(0, 0, 0, 0.06);
}

.participant-feedback::before,
.participant-feedback::after {
  content: "";
  position: absolute;
  left: 0.9rem;
  right: 0.9rem;
  height: 8px;
  background: repeating-linear-gradient(
    135deg,
    var(--teaching-tag-border) 0 6px,
    transparent 6px 12px
  );
  opacity: 0.45;
  pointer-events: none;
}

.participant-feedback::before {
  top: -4px;
}

.participant-feedback::after {
  bottom: -4px;
}

.participant-feedback p {
  margin-bottom: 0.7rem;
}

.participant-feedback p:last-child {
  margin-bottom: 0;
}


.teaching-quote-section {
  margin: 0.4rem 0 1.65rem 0;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.teaching-quote-block {
  display: flex;
  width: 100%;
}

.teaching-quote-block--left {
  justify-content: flex-start;
}

.teaching-quote-block--right {
  justify-content: flex-end;
}

.teaching-quote-card {
  max-width: 78%;
  padding: 1rem 1.15rem;
  border: 1px solid #e4e4e4;
  border-left: 4px solid #d0d0d0;
  border-radius: 0.85rem;
  background: #fafafa;
  color: #222;
  box-shadow: 0 0.25rem 0.75rem rgba(0, 0, 0, 0.04);
}

.teaching-quote-block--right .teaching-quote-card {
  text-align: right;
  border-left: 1px solid #e4e4e4;
  border-right: 4px solid #d0d0d0;
}

.teaching-quote-original {
  margin-bottom: 0.45rem;
  font-size: 1.18rem;
  line-height: 1.6;
  color: #111;
}

.teaching-quote-translation {
  margin-bottom: 0.35rem;
  font-style: italic;
  color: #333;
}

.teaching-quote-source {
  margin-bottom: 0;
  font-size: 0.92rem;
  color: #666;
}

html[data-theme="dark"] .teaching-quote-card,
body[data-theme="dark"] .teaching-quote-card,
[data-bs-theme="dark"] .teaching-quote-card,
html.dark .teaching-quote-card,
body.dark .teaching-quote-card {
  border-color: #4a4a4a;
  border-left-color: #6a6a6a;
  background: #252525;
  color: #f2f2f2;
  box-shadow: 0 0.25rem 0.75rem rgba(0, 0, 0, 0.22);
}

html[data-theme="dark"] .teaching-quote-block--right .teaching-quote-card,
body[data-theme="dark"] .teaching-quote-block--right .teaching-quote-card,
[data-bs-theme="dark"] .teaching-quote-block--right .teaching-quote-card,
html.dark .teaching-quote-block--right .teaching-quote-card,
body.dark .teaching-quote-block--right .teaching-quote-card {
  border-left-color: #4a4a4a;
  border-right-color: #6a6a6a;
}

html[data-theme="dark"] .teaching-quote-original,
body[data-theme="dark"] .teaching-quote-original,
[data-bs-theme="dark"] .teaching-quote-original,
html.dark .teaching-quote-original,
body.dark .teaching-quote-original {
  color: #ffffff;
}

html[data-theme="dark"] .teaching-quote-translation,
body[data-theme="dark"] .teaching-quote-translation,
[data-bs-theme="dark"] .teaching-quote-translation,
html.dark .teaching-quote-translation,
body.dark .teaching-quote-translation {
  color: #e2e2e2;
}

html[data-theme="dark"] .teaching-quote-source,
body[data-theme="dark"] .teaching-quote-source,
[data-bs-theme="dark"] .teaching-quote-source,
html.dark .teaching-quote-source,
body.dark .teaching-quote-source {
  color: #cfcfcf;
}

.photo-credit {
  margin-top: -0.35rem;
  margin-bottom: 1.4rem;
  font-size: 0.86rem;
  color: var(--teaching-muted);
  text-align: right;
}

@media (max-width: 768px) {
  .teaching-entry {
    grid-template-columns: 1fr;
    gap: 0.5rem;
  }

  .teaching-period {
    width: fit-content;
  }

  .teaching-quote-card {
    max-width: 100%;
  }

  .teaching-quote-block--right .teaching-quote-card {
    text-align: left;
    border-left: 4px solid #d0d0d0;
    border-right: 1px solid #e4e4e4;
  }

  .teaching-photo-document--crop-top img,
  .teaching-photo-document--crop-center img,
  .teaching-photo-document--gg-group img {
    height: 260px;
  }
}
</style>
  
<div class="teaching-nav">
  <a href="#teaching-philosophy">Teaching Philosophy</a>
  <a href="#my-path-into-teaching">My Path into Teaching</a>
  <a href="#my-role-as-a-teacher">Teacher Role</a>
  <a href="#didactic-influences-and-design-principles">Design Principles</a>
  <a href="#course-overview">Course Overview</a>
  <a href="#selected-educational-videos">Educational Videos</a>
  <a href="#selected-teaching-examples">Teaching Examples</a>
  <a href="#thesis-supervision">Thesis Supervision</a>
  <a href="#executive-mba-digital-and-green-transition">Executive MBA</a>
  <a href="#business-model-lab-sustainable-business-models">Business Model Lab</a>
  <a href="#assessment-and-learning-outcomes">Assessment</a>
  <a href="#feedback-and-evidence">Feedback</a>
  <a href="#evidence-of-teaching-development">Teaching Development</a>
  <a href="#developing-my-teaching-competence-from-experience-to-professional-practice">Teaching Competence</a>
  <a href="#professional-development-in-teaching">Professional Development</a>
</div>

## Teaching Philosophy

<div class="teaching-quote-section">
  <div class="teaching-quote-block teaching-quote-block--left">
    <div class="teaching-quote-card">
      <p class="teaching-quote-original" lang="zh">學而時習之，不亦說乎？</p>
      <p class="teaching-quote-translation">To learn and to practice what one has learned — is this not a source of joy?</p>
      <p class="teaching-quote-source">— Confucius, <em>Analects</em></p>
    </div>
  </div>

  <div class="teaching-quote-block teaching-quote-block--right">
    <div class="teaching-quote-card">
      <p class="teaching-quote-original" lang="grc">ἃ γὰρ δεῖ μαθόντας ποιεῖν, ταῦτα ποιοῦντες μανθάνομεν.</p>
      <p class="teaching-quote-translation">For the things we have to learn before we can do them, we learn by doing them.</p>
      <p class="teaching-quote-source">— Aristotle, <em>Nicomachean Ethics</em></p>
    </div>
  </div>
</div>

The quote by Confucius contains the character 習 (xí) which can mean practice, review, repeated exercise, and gradually becoming familiar with something. Something is learned, revisited, tried again, and slowly becomes part of how a person sees and acts. Another character in the quote is 說 (yuè), used here in the sense of 悅 (yuè), meaning joy, delight, or inner satisfaction. It attests to the satisfaction that can arise when something has been practiced, understood more deeply, and slowly made one’s own.

Aristotle states something very similar from within another philosophical world. In the phrase ποιοῦντες μανθάνομεν (poioûntes manthánomen), “by doing, we learn,” learning is connected to action. Our capability grows when we try, repeat, correct ourselves, receive feedback, and slowly become more competent.

In the framework below, I take these two persepctives as the philosophical basis of my teaching philosophy. Kant adds another layer to it with "Sapere aude" (have the courage to use your own understanding). This, to me, speaks about intellectual maturity: the courage to think for oneself, to question what is handed down, to examine what others say, and to take responsibility for one’s own judgement. In a time of online sources, generative AI, expert opinions, social media, and ready-made explanations, this matters even more. Students should learn to use books, teachers, digital tools, and AI intelligently.

Finally Seneca’s phrase "Non scholae, sed vitae discimus" (we learn for life, not for school), points toward why we learn at all. Strictly speaking, of course, the phrase is a later reversal of Seneca’s own criticism that education can become too detached from life.  This quote also makes me think back to the early days of universities: In the medieval university, the lecture had a very clear function. A learned person read, explained, interpreted, and transmitted texts that students could usually not access so easily by themselves. In that situation, the lecture was a gateway to knowledge.

Today, the situation is very different though: Knowledge as a scarce ressource is a thing of the past. Students can find explanations, tutorials, online courses, Wikipedia articles, MOOCs, YouTube lectures, and now also generative AI within seconds. If information is everywhere, then the value of a university can no longer lie solely in giving students more information.

But what happens after students have found information? Can they make sense of it? Can they question it? Can they compare it with other perspectives? Can they use it in a situation where the answer is not already clear? This is where I still see the university as a deeply meaningful place. At its best, it is a place where students train their minds, grow as persons, test ideas, receive feedback, and learn to work with problems that matter.

I want my teaching to prepare students for the realities they will face after graduation. Many of them will work in environments that are international, competitive, fast-moving, and often ambiguous. Mere knowledge of concepts or reproducing models is not enough. They need transferable skills, confidence in their own thinking, judgement under uncertainty, and the ability to communicate and act in situations where different people see the problem differently.

This is the point of departure for my teaching philosophy: I understand teaching as the **design of learning spaces**. Such spaces need structure, but they also need openness. In terms of **strcuture**, students need clear concepts, useful frameworks, good examples, and tasks that make sense. In terms of **openness** they need room to ask questions, try things out, make mistakes, compare perspectives, receive feedback, and think again about what they have learned. Good teaching, in this sense, is about creating situations in which knowledge can become something students can actually use.

{% include figure.liquid loading="eager" path="assets/img/Teaching_Philosophy_Concept_2.png" title="Teaching as the Design of Learning Spaces" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">My teaching philosophy in one view: learning spaces combine structure and openness so that knowledge can become judgement, capability, and responsible action.</p>

The figure summarizes the way I currently think about teaching. Students first need concepts and frameworks. These give orientation and help them see a problem more clearly. But concepts should not remain abstract for too long. They become more meaningful when students have to use them in relation to real-world questions, first to questions that already have answers, and later to questions that are not fully solved or neatly prepared in advance.

From there, learning becomes more active. Students apply ideas, experiment with possible solutions, and often **experience moments of productive struggle**. I think these moments are important. Struggling is not a sign of failure. On the contrary, very often, they are exactly the moments in which students begin to understand what a concept really means. Feedback and reflection then help them take the next step: to see what worked, what did not work, and what they would do differently the next time.

**Curiosity is one of the drivers** of this process. Some of the best teaching moments start with very simple questions: What do we observe here? Why might this be the case? What changes if we look at the situation from another perspective? What would happen if we tried a different solution? I try to keep this kind of inquiry alive in my courses. Sometimes this also leads to questions that I cannot answer immediately. I have come to value these moments, because they make the classroom more honest. They show that thinking is still happening.

My role as a teacher is therefore **not** only **to stand at the front of the room** and **transfer knowledge** (which is also refered to in the literature as "sage on the stage"). A good lecture, a good framework, or a well-structured input can save students a lot of confusion. However the classroom shoul not just depend only on me. The value the idea of the **teacher as a “guide on the side”** (in the sense of a mentor). I try to give students enough orientation to start, but also enough autonomy to struggle productively, make choices, and develop their own judgement.

In practice, this is why my teaching style is strongly experiential, problem-oriented, and competence-oriented. I work with case studies, group puzzles, role plays, flipped classroom elements, hands-on workshops, business model tools, simulations, project-based tasks, and challenge-based formats. These methods are useful especially in entrepreneurship, management, organization, and sustainability, because students have to deal with ambiguity, incomplete information, different stakeholder perspectives, and practical consequences.

Students often understand a concept differently once they have had to use it in a case, defend a perspective in a role play, give feedback to another group, or work through the assumptions of a business model. Something changes when learning becomes visible and concrete: It is more than only a model on a slide. It becomes a tool for thinking, and this is an important outcome of teaching: to train the mind to think better.

Demanding learning only works well in an environment where **students feel safe enough to participate**. I want students to feel able to ask questions, offer ideas, disagree respectfully, and speak from their own perspective without being judged too quickly. I value it when they bring in their professional experience, disciplinary background, cultural perspective, or personal way of thinking. Often, these contributions make the classroom more alive and create learning moments that could not have been planned in advance.

Another part of the environment that is important to me is feedback culture. I use lecturer feedback, peer feedback, presentation feedback, discussions, and structured assessment formats to help students see where they stand and what their next step could be. **Good feedback** should be **encouraging**, but it also needs to be **specific**. Otherwise, students may feel supported, but they do not necessarily know how to improve.

In the end, I want my courses to connect knowledge with action. I want students to leave university with clearer concepts, but also with sharper thinking and more confidence to engage with complex problems. In a time when information is abundant, teaching means designing learning spaces in which students can work with knowledge, develop judgement, and find the confidence to contribute responsibly to the world they will work and live in.

## My Path into Teaching

{% include figure.liquid loading="eager" path="assets/img/my_path_to_teaching.png" title="My Path into Teaching" class="img-fluid rounded z-depth-1 mb-4" %}

Teaching entered my life early and in several very different contexts: first through a short PowerPoint teaching session during my high school year in the United States, then through language teaching with Chinese and Taiwanese students in Vienna, later through fourteen months of English teaching at a university in China, and eventually through teaching in environmental science, ecotoxicology, management, entrepreneurship, and sustainability.

Looking back, these experiences shaped my understanding of teaching in many ways. I learned that good teaching needs preparation, structure, and clarity, but also presence, flexibility, experimentation, and a willingness to respond to the people in the room. My early teaching experiences were often improvised and resource-constrained; later, my academic teaching became more systematic through Moodle-based course organization, assessment rubrics, case studies, problem-based learning, thesis supervision, and higher education didactics.

Today, at Graz University of Technology, I approach teaching as an ongoing design and learning process. My work in industry, consulting, environmental research, and psychosocial counseling has strengthened my interest in helping students connect concepts with action, ask better questions, and gain confidence when dealing with complex and open-ended problems. This path has led me to see higher education as a space where students prepare to engage responsibly with the problems of their time.

<details>
<summary><strong>Read the full teaching biography</strong></summary>

Thinking back, teaching seems to have entered my life several times, often in unexpected and very different ways.

<p>One of my first teaching-related experiences took place during my high school year in the United States. In a marketing course, we had a competition in which I won first prize with a PowerPoint presentation. At that time, PowerPoint was not yet as common and taken for granted as it is today. After the competition, my teacher asked me to prepare and teach a two-hour session for my classmates on how to create PowerPoint presentations. I remember this as both exciting and rewarding: for the first time, I had to think about how to explain a tool to others, structure a session, and make knowledge accessible to a group of learners.</p>

<p>At 19, shortly before going to China, I realized that I would soon be teaching without having much prior teaching experience beyond the short PowerPoint session in the United States. I asked myself how I could prepare for this role and, after speaking with colleagues, learned about a didactic course on teaching German as a foreign and second language at the University of Vienna. It seemed to be the best available way to gain at least a first foundation in language teaching.</p>

<p>I attended the course and was introduced to concepts of language didactics, lesson planning, and learner-oriented teaching. As part of this experience, I also observed teaching practice at a German-as-a-foreign-language institution. I remember the teacher’s style as warm, encouraging, and supportive. This made a strong impression on me, because it showed me that teaching could be structured and professional, but at the same time personal, motivating, and relational.</p>

<p>Around the same time, I taught a small group of Chinese and Taiwanese exchange students who wanted to deepen their German language skills and learn more about Austrian culture. The group was small, around eight or nine students, and this created a very personal learning atmosphere. I prepared lesson plans, gave writing assignments, and worked closely with the texts the students produced. Some of them wrote beautiful reflections on how they perceived Austria and Vienna. I used these texts to identify recurring language patterns and mistakes and then created targeted exercises to help them improve.</p>

<p>This was one of my first real experiences of stepping into the role of a teacher. It was not a hierarchical or distant teaching situation, but a warm, authentic, and motivating setting. Looking back, I think this experience shaped something important in my understanding of teaching. Good teaching, as I experienced it there, creates a space in which explanation, attention, trust, dialogue, and curiosity can come together.</p>

<p>At 20, I spent fourteen months teaching English communication and listening classes at Qiqihar University and the Hermann Gmeiner Vocational School in China, with a teaching load of 16 hours per week. I also taught middle school students (class sizes of 80 students per classroom) and worked with a private student that I tutored in English and German. For someone still very young and still learning how to teach, this was a demanding but also formative experience. Especially at the beginning, the conditions were quite simple: for the first months, we had no computer and no internet access. This forced me to work experimentally and creatively. I developed much of the teaching material myself, wrote role plays, prepared students for job interviews, worked with scenes from films, built vocabulary exercises around them, and gained my first experience conducting oral exams.</p>

<p>This period was challenging at first. I had to learn how to stand in front of large groups, create structure, vary methods, and keep students engaged. But it was also formative. By the second semester, I had grown into the role and started to experience teaching as a craft that develops through practice, improvisation, observation, and reflection.</p>

<p>In 2008/2009 I was asked to do private language teaching. I studied Japanese at that time, and my Japanese teacher had asked me if I was willing to teach German as a foreign language to the wife of a Japanese diplomat and the wife of a Japanese professor. I accepted and again found myself in a similar format to what had proven successful earlier: I gave them writing assignments, and that again guided me in where to work with them. We did role plays, conversation exercises, grammar exercises and vocabulary building exercises. </p>

<p>From 2014 to 2017, I taught at the University of Applied Sciences Technikum Wien in areas such as aquatic ecotoxicology, environmental management, metrology, applied research projects, selected topics of environmental management, introductory chemistry laboratory work, endocrine disruptors including laboratory work, environmental chemistry, cell culture techniques, and environmental analysis.</p>

<p>This teaching role emerged quite organically from my master’s thesis work. My thesis had been very well received, and the head of the institute wanted me to stay longer so that the method I had developed could be further used and taught to students. I also had ideas about how the study programme could be developed further. He eventually asked me whether I would be willing to teach, as this would allow him to make me a more substantial offer. I accepted, and this became my first longer academic teaching and research position.</p>

<p>During this period, many aspects of my teaching became more professional. I worked with Moodle-based course organization, laboratory entrance tests, assessment rubrics, LaTeX-based exams, problem-based learning, case studies, and thesis supervision. I was also among the first in the programme to work more explicitly with case studies and later actively contributed to the introduction of problem- and challenge-based learning.</p>

<p>One experience that stayed with me was the Applied Research Project. I developed a case study for the course and coached a group of students through their project work. They became highly engaged and eventually won the first prize with their poster. I remember this as a particularly rewarding mentoring experience, because I could see how students grew into the topic, took ownership of their work, and became proud of the result.</p>

<p>I also supervised my first master’s theses during this period. This taught me how important it is to find the right level of feedback: not too directive, not too detailed, but structured enough to help students move forward. I began to understand supervision as a process of orientation, encouragement, and gradual academic independence.</p>

<p>Another important development was assessment. I introduced a grading rubric for laboratory reports based on the IMRAD structure, which created a more transparent basis for evaluating student work and later became useful for other lecturers as well. I also developed a grading rubric for student presentations. In lectures, I worked strongly with visual material and personal stories from laboratory work and research experience, because I wanted students to connect abstract concepts with concrete scientific practice.</p>

<p>Since joining Graz University of Technology, I have approached teaching development more consciously and systematically. After several years in industry, returning to academia felt energizing. I enjoy the intellectual exchange, the work with students, the possibility to teach in a team, and the fact that teaching itself can become an ongoing learning process.</p>

<p>I also notice that I now enter the classroom with more life and work experience than I did in my earlier teaching years. My time in industry, consulting, environmental research, and psychosocial counseling has changed the way I look at learning. I am less interested in students simply reproducing content, and more interested in helping them make connections, apply concepts, ask better questions, and gain confidence when dealing with complex and open-ended problems.</p>

<p>Over time, I have come to the conclusion that it is one of the central tasks of higher education that we prepare students to work on the problems of their time. These problems are rarely solved by memorizing finished answers. They require students to engage with uncertainty, to work with real or realistic challenges, to listen to different perspectives, and to develop their own capacity for judgment and action.</p>

<p>This is one reason why approaches such as Education for Sustainable Development resonate strongly with me. They ask students to think in systems, to collaborate, to reflect on values and consequences, and to develop problem-solving competence in situations where there may be no single correct answer. I find this especially relevant in entrepreneurship, management, and sustainability-related teaching.</p>

<p>For me, this is also connected to a broader responsibility of university teaching. Students will later contribute in companies, public institutions, political contexts, entrepreneurial projects, research environments, or leadership roles. I want my teaching to support them in becoming more capable of engaging with complexity and contributing responsibly wherever they will eventually work.</p>

</details>

<div class="mb-5"></div>

## My Role as a Teacher

A concept that has stayed with me since my time as a lecturer at the UAS Technikum Wien is the idea of being a **“guide on the side”** rather than only a **“sage on the stage.”** I encountered this formulation in the context of problem-based learning and it resonated strongly with me.

Students need orientation, frameworks, examples, and, more often than not, also a well-structured explanation. I still use PowerPoint and other forms of structured input when they help to clarify concepts. But I do not see my role as being the person who simply transfers knowledge from the front of the room. Especially in times of generative AI and rapidly changing knowledge environments, teaching cannot be reduced to knowing everything in advance and presenting it perfectly.

I understand my role more as one of designing and facilitating learning situations. I try to create settings in which students can work with concepts, ask questions, test ideas, compare perspectives, and gradually develop their own understanding. Depending on the situation, this may involve slides, blackboard work, flipcharts, worksheets, role plays, group discussions, case studies, peer feedback, or visible outputs such as posters, canvases, models, and presentations.

I also try to create a classroom atmosphere that is warm, respectful, and intellectually alive. I value it when students bring in their own experiences, disciplinary perspectives, professional knowledge, or critical questions. This diversity makes the classroom richer.


## Didactic Influences and Design Principles

My teaching design is guided by a small number of didactic frameworks that I use as practical orientation tools. They help me think about what students should learn, how learning activities should be structured, how assessment can support learning, and how students can become active participants in their own competence development.

The following frameworks have become reference points for me that I consult regarding how I design teaching, learning activities, and assessment. Some of them overlap. I like to see them as "practical lenses" through which I create new learning situations.

<div class="row align-items-start mt-4 mb-5">
  <div class="col-md-5" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/constructive_alignment.png" title="Constructive Alignment" class="img-fluid rounded z-depth-1" %}

  </div>

  <div class="col-md-7" markdown="1">

#### Constructive Alignment

Constructive alignment helps me connect intended learning outcomes, teaching and learning activities, and assessment formats. In my teaching practice, this means that I try to design sessions backwards: first asking what students should be able to do, then choosing activities that allow them to practice this, and finally using assessment formats that make these competences visible.

For chosing the depth of learning activities, Bloom's Taxonomy has become helpful. For choosing the concrete learning and teaching activities I refer to "education for sustainable development" and "the five practices of entrepreneurship education".

  </div>
</div>

<div class="row align-items-start mt-4 mb-5">
  <div class="col-md-5" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/blooms_taxonomy.png" title="Bloom's Taxonomy" class="img-fluid rounded z-depth-1" %}

  </div>

  <div class="col-md-7" markdown="1">

#### Bloom’s Taxonomy

Bloom’s Taxonomy supports my thinking about the depth of learning. It reminds me to design activities and exam questions in such a way that they go beyond the level of remembering and understanding, and move towards the higher levels of applying, analyzing, evaluating, and creating.

Examples of how I have used this so far are: classifying leadership behavior, analyzing organizational structures, evaluating business model options, developing personas and organizatas, creating market-sizing logic, designing business plan sections, and making students actively participate in reflecting the quality of startup ideas of other groups through a role card set. And of course many illustrative open exam questions for the exam general management and organisation.

  </div>
</div>

<div class="row align-items-start mt-4 mb-5">
  <div class="col-md-5" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/education_for_sustainable_development.png" title="Education for Sustainable Development" class="img-fluid rounded z-depth-1" %}

  </div>

  <div class="col-md-7" markdown="1">

#### Education for Sustainable Development

Education for Sustainable Development has become an important reference point for my teaching. It emphasizes competences such as systems thinking, anticipatory thinking, critical thinking, normative competence, collaboration, problem solving, and self-competence.

These competences are difficult to develop through input alone. They require open problems, discussion, perspective-taking, experimentation, and reflection. For this reason, ESD connects closely with my interest in challenge-based learning and in teaching formats that ask students to work with complexity rather than only reproduce established answers. So far I have applied the following concepts from this framework: case studies, group puzzles and problem-based learning.

  </div>
</div>

<div class="row align-items-start mt-4 mb-5">
  <div class="col-md-5" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Babson_5_practices2.png" title="Five Practices of Entrepreneurship Education" class="img-fluid rounded z-depth-1" %}

  </div>

  <div class="col-md-7" markdown="1">

#### Five Practices of Entrepreneurship Education

The five practices of entrepreneurship education (play, empathy, creation, experimentation, and reflection) provide a useful language for the kind of entrepreneurship learning spaces that I want to create. They shift the focus from merely learning concepts about entrepreneurship toward practicing entrepreneurial thinking and action.

In my courses, these practices appear in role plays, group puzzles, customer personas, business model games, pitch feedback, prototyping exercises, and reflective discussions. Students experiment with perspectives, develop ideas, test assumptions, receive feedback, and revise their thinking. This makes entrepreneurship education more active, embodied, and practice-based.

  </div>
</div>


## Course Overview

{% include figure.liquid loading="eager" path="assets/img/Courses.png" title="Course Overview" class="img-fluid rounded z-depth-1 mb-4" %}

The following overview provides a compact view of selected teaching activities across institutions and phases of my career. It starts with my current teaching and then moves back chronologically.

<div class="teaching-timeline">

<div class="teaching-entry">
  <div class="teaching-period">2026–present</div>
  <div class="teaching-content">
    <h4>TU Graz Life Long Learning</h4>

    <p><strong>Programme:</strong> Executive MBA Digital Leadership - Green Microelectronics</p>

    <p><strong>Courses / Teaching Areas:</strong></p>
    <div class="course-tags">
      <span><span class="course-type">MOD</span> Digital & Green Economy <span class="course-term">ST2026</span></span>
      <span><span class="course-type">MOD</span> Digital Strategies & Business Modelling <span class="course-term">ST2026</span></span>
    </div>

    <p><strong>Format:</strong> Executive education, case discussion, simulation, transfer exercises</p>
  </div>
</div>

  <div class="teaching-entry">
    <div class="teaching-period">2024–present</div>
    <div class="teaching-content">
      <h4>Graz University of Technology</h4>
      <p><strong>Programmes / Student Groups:</strong> Master students in Software Engineering and Management; master students in Production Science and Management; bachelor students in Wirtschaftsingenieurwesen-Maschinenbau (industrial engineering with mechanical engineering focus)</p>
      <p><strong>Courses / Teaching Areas:</strong></p>
<div class="course-tags">
  <span><span class="course-type">UE</span> General Management and Organization <span class="course-term">ST2024</span><span class="course-term">ST2025</span><span class="course-term">ST2026</span></span>
  <span><span class="course-type">UE</span> Unternehmensführung und Organisation <span class="course-term">WT2024</span><span class="course-term">WT2025</span></span>

  <span><span class="course-type">VO</span> Entrepreneurship <span class="course-term">ST2024</span><span class="course-term">ST2025</span><span class="course-term">ST2026</span></span>
  <span><span class="course-type">UE</span> Entrepreneurship <span class="course-term">ST2024</span><span class="course-term">ST2025</span><span class="course-term">ST2026</span></span>

  <span><span class="course-type">VO</span> Unternehmensgründung <span class="course-term">WT2024</span><span class="course-term">WT2025</span></span>
  <span><span class="course-type">UE</span> Unternehmensgründung <span class="course-term">WT2024</span><span class="course-term">WT2025</span></span>

  <span><span class="course-type">SE</span> Gründungsgarage / Startup Garage <span class="course-term">WT2024</span><span class="course-term">ST2025</span><span class="course-term">WT2026</span><span class="course-term">ST2026</span></span>
  <span><span class="course-type">PR</span> Bachelor Projects <span class="course-term">ST2025</span><span class="course-term">ST2026</span></span>
  <span><span class="course-type">PR</span> Master Projects <span class="course-term">ST2025</span><span class="course-term">WT2025</span><span class="course-term">ST2026</span></span>

  <span><span class="course-type">WS</span> Sustainable Business Models for SMEs <span class="course-term">ST2026</span></span>
</div>

      <p class="course-note">Term tags indicate the semesters in which the respective course or supervision activity was taught, thesis supervision activities are listed from their first documented supervision semester.</p>

      <p><strong>Format:</strong> Lectures, practical courses, seminars, project supervision, business model development workshops</p>
    </div>
  </div>

<div class="teaching-entry">
  <div class="teaching-period">2014–2017</div>
  <div class="teaching-content">
    <h4>UAS Technikum Wien</h4>

<p><strong>Programmes / Student Groups:</strong> Master students in Environmental Management and Ecotoxicology; bachelor students in Biomedical Engineering, Mechanical Engineering, and Industrial Engineering</p>

<p><strong>Faculty / Departmental Context:</strong> Faculty of Life Science Engineering / Department Life Science Engineering</p>

<p><strong>Documented Courses / Teaching Areas by Competence Field:</strong></p>

<div class="competence-field-bubble"><span class="competence-field-label">Competence Field:</span><span class="competence-field-name">Chemical Engineering &amp; Ecotoxicology</span></div>
<div class="course-tags">
  <span><span class="course-type">PRJ</span> Applied Research Project in Ecotoxicology <span class="course-term">WT2014</span><span class="course-term">WT2015</span></span>
  <span><span class="course-type">PRJ</span> Applied Research Project in Environmental Management <span class="course-term">WT2015</span><span class="course-term">WT2016</span></span>

  <span><span class="course-type">ILV</span> Endocrine Substances – Environmental Hormones <span class="course-term">WT2014</span><span class="course-term">WT2015</span></span>
  <span><span class="course-type">LAB</span> Endocrine Substances – Environmental Hormones Laboratory <span class="course-term">WT2014</span><span class="course-term">WT2015</span><span class="course-term">WT2016</span></span>

  <span><span class="course-type">LAB</span> Laboratory Measurement and Experimental Methods <span class="course-term">WT2014</span></span>
  <span><span class="course-type">VO</span> Measurement and Experimental Methods <span class="course-term">WT2016</span></span>

  <span><span class="course-type">VO</span> Current Topics in Environmental Management <span class="course-term">ST2015</span></span>
  <span><span class="course-type">UE</span> Current Topics in Ecology <span class="course-term">WT2015</span></span>

  <span><span class="course-type">ILV</span> Aquatic Ecotoxicology <span class="course-term">WT2015</span></span>
  <span><span class="course-type">LAB</span> Laboratory Aquatic Ecotoxicology <span class="course-term">WT2015</span></span>

  <span><span class="course-type">ILV</span> Special Environmental Chemistry <span class="course-term">ST2015</span><span class="course-term">ST2016</span></span>
  <span><span class="course-type">ILV</span> Preparatory Course for the Applied Research Project <span class="course-term">ST2015</span></span>

  <span><span class="course-type">SE</span> Diploma Thesis Seminar <span class="course-term">ST2016</span></span>

  <span><span class="course-type">LAB</span> Introduction to Chemistry Laboratory <span class="course-term">WT2014</span><span class="course-term">WT2015</span><span class="course-term">WT2016</span></span>

  <span><span class="course-type">LAB</span> Technical Chemistry Laboratory <span class="course-term">ST2015</span><span class="course-term">ST2016</span></span>
</div>

<div class="competence-field-bubble"><span class="competence-field-label">Competence Field:</span><span class="competence-field-name">Cell Technologies &amp; Biomaterials</span></div>
<div class="course-tags">
  <span><span class="course-type">ILV</span> Preparatory Course for the Applied Research Project <span class="course-term">ST2015</span></span>
  <span><span class="course-type">SUP</span> Thesis Supervision / Master’s Thesis Review <span class="course-term">ST2016</span></span>
</div>

<div class="competence-field-bubble"><span class="competence-field-label">Competence Field:</span><span class="competence-field-name">Life Science Engineering</span></div>
<div class="course-tags">
  <span><span class="course-type">ILV</span> Special Applications of Environmental Technology <span class="course-term">ST2015</span><span class="course-term">ST2016</span></span>
  <span><span class="course-type">LAB</span> Cell Biology Laboratory <span class="course-term">WT2014</span></span>
  <span><span class="course-type">LAB</span> Laboratory Instrumental Analytics <span class="course-term">WT2014</span></span>
</div>

<p><strong>Format:</strong> Lectures, integrated courses, laboratories, exercises, research seminars, project supervision, thesis supervision</p>

  </div>
</div>

<div class="teaching-entry">
  <div class="teaching-period">2003–2004</div>
  <div class="teaching-content">
    <h4>Qiqihar University</h4>

    <p><strong>Programme:</strong> Bachelor of Arts programme for English majors, first and second year</p>

    <p><strong>Courses / Teaching Areas:</strong></p>
    <div class="course-tags">
      <span><span class="course-type">COURSE</span> Oral English / English Communication <span class="course-term">WT2003</span><span class="course-term">ST2004</span><span class="course-term">WT2004</span></span>
      <span><span class="course-type">COURSE</span> English Listening <span class="course-term">WT2003</span><span class="course-term">ST2004</span><span class="course-term">WT2004</span></span>
    </div>

    <p><strong>Format:</strong> Regular university language courses with compulsory attendance and final oral assessment/examination. Teachingload: 16 contact hours/week</p>
  </div>
</div>

  <div class="teaching-entry">
    <div class="teaching-period">2003–2004</div>
    <div class="teaching-content">
      <h4>Hermann Gmeiner Vocational School, China</h4>

      <p><strong>Courses / Teaching Areas:</strong></p>
      <div class="course-tags">
        <span><span class="course-type">COURSE</span> English Communication <span class="course-term">WT2003</span><span class="course-term">ST2004</span><span class="course-term">WT2004</span></span>
      </div>

      <p><strong>Format:</strong> Regular vocational school language course with compulsory attendance and final oral assessment/examination</p>
    </div>
  </div>

  <div class="teaching-entry">
    <div class="teaching-period">2003</div>
    <div class="teaching-content">
      <h4>University of Vienna</h4>

      <p><strong>Courses / Teaching Areas:</strong></p>
      <div class="course-tags">
        <span><span class="course-type">TUT</span> German as a Foreign Language <span class="course-term">ST2003</span></span>
      </div>

      <p><strong>Format:</strong> Tutorial / language teaching for Chinese and Taiwanese exchange students</p>
    </div>
  </div>

  <div class="teaching-entry">
    <div class="teaching-period">2001</div>
    <div class="teaching-content">
      <h4>Winton Woods High School, USA</h4>

      <p><strong>Courses / Teaching Areas:</strong></p>
      <div class="course-tags">
        <span><span class="course-type">TUT</span> Introductory PowerPoint session</span>
      </div>

      <p><strong>Format:</strong> Short peer tutorial</p>
    </div>
  </div>

</div>

<p class="course-legend">
  <strong>Course type abbreviations:</strong>
  VO = lecture, UE = practical course/tutorial, ILV = integrated course, SE = seminar, PR/PRJ = project-based course, LAB = laboratory, WS = workshop, MOD = module, SUP = supervision, TUT = tutorial. WT = winter term, ST = summer term.
</p>

## Selected Educational Videos

In addition to classroom-based teaching, I have developed educational videos that support asynchronous learning. These videos are documented as teaching-related outputs in the TU Graz research and knowledge documentation system and are available through TU Graz TUbe.

Note: The videos require TU Graz login credentials in order to be viewed.

### Business Model Innovation

This educational video introduces the concept of business model innovation and explains how firms create, deliver, and capture value through the design of their business models. It discusses why technological innovation alone does not automatically generate economic value and why adapting or redesigning the business model can be crucial.

The video also explains how companies develop new business models by moving beyond their core business, exploring adjacent opportunities, and identifying white-space opportunities.

**Language:** English  
**Subtitle:** How firms create, deliver and capture value through innovative business models  
**Video:** [Watch on TUbe](https://tube.tugraz.at/portal/watch/c2ff631f-cd15-4fe7-947b-4bc1d26aea36)  
**Documentation:** [TU Graz Pure / OKD entry](https://tugraz.elsevierpure.com/en/publications/business-model-innovation-how-firms-create-deliver-and-capture-va/)

### Circular Economy

This educational video introduces the circular economy as a systemic perspective on material and energy flows between the technosphere and the biosphere. It explains why circularity was historically the default condition of materially constrained societies and how industrialization enabled the emergence of the linear economy.

The video presents circular economy as a design challenge that goes beyond recycling and focuss on reducing resource inflows, strengthening internal loops, preserving product and material value, and limiting waste outflows. It also introduces the R-Hierarchy of circularity and connects circular economy to the ecological-economic distinction between an “empty world” and a “full world”.

**Language:** English  
**Video:** [Watch on TUbe](https://tube.tugraz.at/portal/watch/17135f83-51fb-4b15-8d98-4e198e1e4766)  
**Documentation:** [TU Graz Pure / OKD entry](https://tugraz.elsevierpure.com/en/publications/circular-economy/)

### Sustainable Business Models

This educational video introduces the concept of sustainable business models and explains how business models can contribute to addressing sustainability challenges. It discusses different levels of sustainability ambition, ranging from eco-efficiency and net-zero approaches to circular economy, sufficiency, net-positive, and flourishing perspectives.

The video explains how business models create, deliver, and capture value, and how sustainable, circular, and regenerative business models extend this logic by integrating environmental and social value creation.

**Language:** English  
**Video:** [Watch on TUbe](https://tube.tugraz.at/portal/watch/43505ac5-9268-4b01-afca-0527c00873cf)  
**Documentation:** [TU Graz Pure / OKD entry](https://tugraz.elsevierpure.com/en/publications/sustainable-business-models-2/)


## Selected Teaching Examples

The following examples illustrate how I have translated conceptual frameworks into applied learning formats. Many of these formats emerged from a very practical question: how can I move students from listening to concepts toward working with them?

### Entrepreneurship: Business Plan Group Puzzle

<div class="row align-items-start mt-3 mb-4 teaching-photo-grid">
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/BP_group.jpg" title="Business Plan Group Puzzle" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/BP_executive_summary2.jpg" title="Business Plan Group Puzzle: Executive Summary" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/BP_Market_Plan.jpg" title="Business Plan Group Puzzle: Market and Marketing" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

In the Entrepreneurship course, I redesigned the business plan module. Previously, this part of the course was more input-heavy. I transformed it into a group puzzle.

Each group receives a text on one section of the business plan. Students read the text, highlight the most important ideas, discuss the content, and develop a graphical representation on a flip chart. They then present their section to the class.

This format changes the energy of the session. Students work actively with the material, negotiate what is important, create a visual synthesis, and explain the content to their peers. It also makes the business plan feel less like a static document and more like a structured tool for developing and communicating a venture.

### Entrepreneurship: Promoter vs. Trustee Role Play

<div class="row align-items-start mt-3 mb-4 teaching-photo-document teaching-photo-document--crop-top">
  <div class="col-12 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/ENTR_Promotor_Trustee_Roleplay.jpg" title="Promoter vs. Trustee Role Play Materials" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

One part of the Entrepreneurship course deals with different forms of entrepreneurial and administrative behavior. In the past, I explained the distinction between promoter and trustee logic mainly through theoretical input. I noticed that this became quite demanding for students, especially when the input block became too long.

I therefore redesigned this part as a role play. Students work in pairs and take opposing roles: one person argues from the perspective of a promoter, the other from the perspective of a trustee. They choose from several startup-related scenarios and discuss the situation from their assigned perspective. In a second round, they switch roles.

The aim is that students experience what it feels like to argue from these positions. This helps them understand that both perspectives can be part of entrepreneurial thinking and behavior. The format has led to more energy in the classroom and has received very positive feedback from students.

<div class="participant-feedback" markdown="1">

**Student feedback, anonymized:**

*“It was fun to explore entrepreneurial behavior versus trustee behavior. We had a hard battle, but reached a conclusion.”*

*“Definitely more engaging than a lecture on the topic. You should keep this format. One or two scenarios were not clear, though; it would have helped if you had included an example there.”*

</div>

### Entrepreneurship: Market Sizing and Customer Segmentation

<div class="row align-items-start mt-3 mb-4 teaching-photo-document teaching-photo-document--crop-center">
  <div class="col-12 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/ENTR_Market_Sizing_Customer_Segmentation.jpg" title="Market Sizing and Customer Segmentation Materials" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

In the marketing part of the Entrepreneurship course, I introduced several worksheets to make core marketing concepts more tangible. For market sizing, I work with the concepts of PAM, TAM, SAM, and SOM. I first go through an illustrative example with the students and then use a mix-and-match exercise where they connect the terms with the correct definitions and interpretations.

I use a similar approach for traditional marketing numbers such as market volume, market potential, and related concepts. These terms can easily remain abstract if they are only explained verbally. By turning them into a matching and application exercise, students engage with the distinctions more actively.

I also introduced visual organizers such as personas (B2C) and organizatas (B2B) to help students better understand customer segmentation and customer targeting. These materials help students move from abstract market definitions toward a more concrete understanding of customer groups, needs, frustrations, and decision-making contexts.

### Entrepreneurship: Entrepreneurial Marketing Activities

In the entrepreneurial marketing section, I use another mix-and-match worksheet to help students distinguish between different marketing approaches such as guerrilla marketing, viral marketing, and word-of-mouth marketing.

The purpose of the exercise is to make students actively work with the language of entrepreneurial marketing. Instead of only hearing examples, they identify, compare, and classify different activities. This has made the marketing section more interactive and easier to grasp. In addition to that, I show some funny pictures of very creative past guerrilla marketing activities by several well-known companies. This is a great way to end the input session of "the marketing plan".

### Entrepreneurship: Design Thinking Session

<div class="row align-items-start mt-3 mb-4 teaching-photo-grid">
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/DesignThinking2.jpg" title="Design Thinking Session" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/DesignThinking1.jpg" title="Design Thinking Prototyping Materials" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Design_Thinking3.jpg" title="Design Thinking Prototype" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

In the Entrepreneurship course, I facilitate a Design Thinking session based on the Stanford d.school “Lunch Experience” materials. Here I want to make a disclaimer: I did not develop this format myself, and I also did not introduce it to the course. This was done by a former colleague and during my very first iteration of the course I participated in this activity together with the other students of the course. I remain committed to teaching it, because I myself experienced a lot of fun doing it and because it allows students to experience a complete innovation process in a short and accessible way.

Students move through the process of understanding user needs, interviewing, ideating, prototyping, testing, and reflecting. This makes Design Thinking more tangible than a purely conceptual explanation. The session is often lively with activating and reflective music playing in the background, a countdown timer running and me in my facilitator role giving instructions and encouraging students. It helps students experience how customer orientation, rapid prototyping, and feedback can support the development of entrepreneurial ideas. I think this activity is a big learning experience for how to approach product innovation that they will not forget so easily.

<div class="participant-feedback" markdown="1">

**Student feedback, anonymized:**

*“It was a really fun exercise.”*

*“Now I understand the process so much better because I experienced it.”*

</div>

### Entrepreneurship: Pitch Feedback Role Cards
{% include figure.liquid loading="eager" path="assets/img/roleplay_feedback_cards3.png" title="Pitching Feedback Cards" class="img-fluid rounded z-depth-1 mb-4" %} 

For the summer semester 2026 iteration of the course, I developed a role-card format for pitch feedback. Students listened to the pitch of another group from a specific role perspective, for example as an investor, media reporter, business angel, rhetoric coach, or potential customer.

The goal of this activity was to make the feedback that students give more structured and more diverse. Instead of the usual general comments such as “I liked it” or “the pitch was good”, students are encouraged to ask questions and give feedback from a defined role. I expected this to support deeper peer learning and help students understand that pitches are evaluated differently depending on the stakeholder perspective. The activity was very well received by both my colleague that I am co-teaching this course with and the student groups and led to deeper, more alive and more honest feedback and audience questions.

<div class="participant-feedback" markdown="1">

**Student feedback, anonymized:**

*“The role cards were useful. I feel like they gave me the permission to also give critical feedback.”*

*“The role cards made me focus on one aspect and ask questions from that perspective.”*

*“I liked that the role cards made us also evaluate the rhetoric and pitching skills of the other groups.”*

</div>

<div class="participant-feedback" markdown="1">

**Feedback evidence, summer term 2026:**

At the end of the course I carried out a short survey through feedbackR: **15 of 17 responding students** stated that they preferred giving questions and feedback with role cards rather than without them. Across the scaled items, the strongest feedback signal I received was that the role cards made feedback more diverse. Students also reported that the cards helped them focus on specific aspects, ask more role-specific questions, and formulate more constructive comments.

**What I will improve next time:**

The feedback was encouraging. For the next iteration, I will introduce the role cards with one worked example and prepare a slightly larger card set (expand it so that it can be adapted to another presentation session with a thematic focus), so that the questions become even more varied and less repetitive.

</div>

<details class="participant-feedback" markdown="1">
<summary><strong>Show survey setup and item wording</strong></summary>

**Setup of the survey:**

The short feedbackR survey contained **10 Likert-type items** on the role-card method, **one preference question**, and **three open questions**. For the scaled items, students responded on the following scale:

| Value | Meaning | Interpretation in the plots |
|---:|---|---|
| 1 | strongly agree | positive / agreement |
| 2 | agree | positive / agreement |
| 3 | somewhat agree | positive tendency |
| 4 | somewhat disagree | negative tendency |
| 5 | disagree | negative / disagreement |
| 6 | strongly disagree | negative / disagreement |

For the visual summaries below, values **1–3** indicate agreement or a positive tendency, while values **4–6** indicate disagreement or a negative tendency. The scaled items were answered by **18 students**; the final preference question was answered by **17 students**.

**Scaled survey items:**

| No. | Survey item |
|---:|---|
| 1 | In the first presentation session, you received a role card. Please give your personal assessment: The task connected to taking on a specific role was clearly formulated, and I knew what I was expected to do. |
| 2 | I found that the group discussion became more lively through the use of the role cards. |
| 3 | I gave more diverse feedback through the use of the role cards than I would have given without them. |
| 4 | By taking on a specific role, I gained new perspectives that I probably would not have considered otherwise. |
| 5 | Through the use of the role cards, I asked questions from a role-specific perspective that I probably would not have taken otherwise. |
| 6 | I found that the role cards helped me better understand what makes questions and feedback on presentations useful and constructive. |
| 7 | The role cards stayed in my mind during later presentation sessions, even when they were no longer used explicitly. |
| 8 | I found that the role cards positively influenced the way I asked questions or gave feedback in later sessions without role cards. |
| 9 | When my group was presenting, I noticed a difference in the types of questions, feedback, or points of attention raised when role cards were used compared to later sessions without role cards. |
| 10 | When my group was presenting, I found that the feedback we received through the role card method was more specific and useful than feedback in later sessions without role cards. |

**Preference question:**

Students were also asked: **“When asking questions and giving feedback on presentations, I prefer …”** with the two answer options **“… the method with role cards.”** and **“… the method without role cards.”** This is the question visualized in the first figure below.

**Open questions:**

The survey also included three open questions: (1) **“Please briefly explain your answer to the previous question.”** (2) **“If the role cards influenced your later questions or feedback, please briefly explain how.”** and (3) **“What should be changed or improved if role cards are used again in future presentation sessions?”** The final thematic plot summarizes the recurring themes in these written responses.

</details>

<!-- ROLE-CARDS-2026-COMPARISON:BEGIN -->

#### Follow-up evaluation: comparing summer and winter 2026

<div class="participant-feedback" markdown="1">

**Interim evaluation — 4 December 2026**

In the summer semester, I used the role cards during the initial pitch. In the winter semester, I deliberately alternated role-card and open-feedback sessions, using the cards for the business idea pitch and the market analysis pitch. This gave students further opportunities to experience both formats. The winter course is still ongoing.

| Term | Pitch 1 | Pitch 2 | Pitch 3 | Pitch 4 | Votes per scaled item |
|---|---|---|---|---|---:|
| Summer 2026 | With cards | Open feedback | Open feedback | Open feedback | 18 |
| Winter 2026 | With cards | Open feedback | With cards | Open feedback | 18 |

**18 votes per scaled item and term · 360 scaled-item votes · 28 of 35 preference responses (80.0%) in favour of role cards.**

The follow-up survey used the same six-category response scale, preference question, and three open questions. The introductory wording of summer item 1 was edited when the summer survey was accidentally reopened before the winter copy was created. Its original wording is preserved above. Because the feedbackr exports contain aggregate counts, I cannot verify person-level linkage across items or calculate individual learning trajectories.

</div>

#### Agreement is not the same as method preference

Across the ten scaled items, agreement (categories 1–3) increased from **84.4% (152/180)** in summer to **86.7% (156/180)** in winter. Stronger agreement (categories 1–2) increased from 52.8% to 57.8%, whereas the highest category alone decreased from 23.3% to 15.0%. The preference for role cards fell from 88.2% to 72.2%. These are aggregate item-vote summaries, not a validated composite score or a percentage of unique students. For me, the contrast highlights that students may value structured feedback without wanting to use it every time.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/05_evaluation_overview.png" title="Role cards evaluation 2026: agreement versus preference" class="img-fluid rounded z-depth-1 mb-4" %}

Most respondents in both terms preferred role cards, although preference was lower in the winter term. This is worth considering alongside the positive item-level ratings: appreciating the structure of the method does not necessarily mean preferring it in every discussion.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/03_method_preference.png" title="Method preference: summer and winter 2026" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Summer: 15/17 (88.2%); winter: 13/18 (72.2%). The denominators differ because the summer preference item received one fewer vote.</p>

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/01_likert_distributions.png" title="Full Likert response distributions by cohort" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Each bar contains 18 votes. Agreement (categories 1–3) extends to the left of the zero line; disagreement (categories 4–6) extends to the right. Segment labels show counts when at least two votes fall in the category. The six-point scale has no neutral category.</p>

#### Perspective-taking as a consistent perceived benefit

Across both cohorts, 16 of 18 votes per term indicate at least some agreement with gaining new perspectives (Q4) and asking role-specific questions (Q5). In the winter term, 18 of 18 votes indicate agreement with task clarity (Q1), compared with 17 of 18 in summer.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/02_agreement_comparison.png" title="Agreement and stronger agreement across cohorts" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Categories 1–3 capture at least some agreement; categories 1–2 capture stronger agreement. These are descriptive item-level summaries.</p>

For Q9, stronger agreement that presenting groups noticed a difference in feedback increased from 9/18 (50.0%) to 13/18 (72.2%); overall agreement remained 16/18 in both terms. Q10, perceived specificity and usefulness, remained at 15/18 overall agreement; stronger agreement fell from 10/18 to 8/18. A perceived difference is therefore not equivalent to improved perceived quality.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/04_dot_box_distributions.png" title="Dot plots with overlaid boxplots" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">One dot represents one observed item vote reconstructed from the aggregate category frequencies. Boxes indicate Q1–Q3, the line the median, and whiskers the observed range within 1.5 × IQR. Diamonds indicate arithmetic means (descriptive only). Dots are offset to reduce overlap; respondent identities and cross-item linkage are unavailable.</p>

#### Internalization and transfer

The immediate benefits appear more consistently than the perceived transfer to later sessions without cards. Recall (Q7) was endorsed by 11/18 in summer and 12/18 in winter; later influence on feedback (Q8) by 13/18 and 14/18, respectively. Stronger agreement fell by one vote on each transfer item. Repeating the cards alone therefore does not establish an improvement in transfer.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/06_internalization_transfer.png" title="Immediate experience versus internalization and transfer" class="img-fluid rounded z-depth-1 mb-4" %}

<div class="participant-feedback" markdown="1">

**Student perspectives on transfer (selected anonymous responses):**

*“I had the mindset of the roles in the back of my head”* — summer 2026

*“Somewhat agree: Am besten funktionieren die Rolecards wenn man sie vor sich hat”* — winter 2026

*English translation: Somewhat agree: The role cards work best when you have them in front of you.*

</div>

These contrasting comments suggest that the perspectives may remain accessible to some students, whereas others perceive the cards as a situational support. I would like to explore how a temporary scaffold might become a more autonomous feedback practice.

#### Individual attention and collective perspective diversity

The open responses (22 summer entries and 37 winter entries, including placeholders) suggest a tension between individual focus, collective diversity of perspectives and freedom to ask questions. Some students described more focused observation and deeper questions; others described narrowing attention or a wish for more spontaneous contributions. A particularly interesting observation is that what helps the group may not always help the individual listener in the same way.

{% include figure.liquid loading="lazy" path="assets/img/role_cards_2026/07_perspective_taking_paradox.png" title="Hypothesized mechanism: focused versus distributed attention" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Conceptual interpretation, not a validated causal model. Assigned roles may focus individual attention and, if complementary perspectives are shared, broaden collective coverage. The potential loss of individual breadth is a boundary condition to investigate.</p>

**Reflection and next steps.** The qualitative observations are preliminary and not systematically coded frequency estimates. The winter evaluation is an interim snapshot; voluntary late responses, if collected under comparable and ethically appropriate conditions, will be documented separately before updating the comparison. I also intend to explore the experiences more deeply through qualitative follow-up, subject to the appropriate research-ethics clarification.

For the next iteration, I intend to consider flexible role prompts, clearer examples, opportunities to rotate roles and a short reflection on how students apply perspectives when the cards are absent. The current evidence is exploratory and based on retrospective self-report in different cohorts, with different pitch topics and exposure patterns. It does not establish a causal effect, objectively measured feedback quality, or individual learning trajectories. Further evaluation and appropriate research-ethics clarification are planned before additional research use.

<details class="participant-feedback" markdown="1">
<summary><strong>Show exact vote counts and agreement table</strong></summary>

| Item | SS counts (1–6) | WS counts (1–6) | SS 1–3 | WS 1–3 | SS 1–2 | WS 1–2 |
|---|---|---|---:|---:|---:|---:|
| Q1 Task clarity | 6 / 5 / 6 / 0 / 1 / 0 | 5 / 10 / 3 / 0 / 0 / 0 | 94.4% | 100.0% | 61.1% | 83.3% |
| Q2 Livelier discussion | 7 / 4 / 5 / 1 / 1 / 0 | 6 / 5 / 6 / 0 / 1 / 0 | 88.9% | 94.4% | 61.1% | 61.1% |
| Q3 More diverse feedback | 5 / 8 / 5 / 0 / 0 / 0 | 2 / 13 / 1 / 0 / 2 / 0 | 100.0% | 88.9% | 72.2% | 83.3% |
| Q4 New perspectives | 2 / 7 / 7 / 1 / 1 / 0 | 1 / 10 / 5 / 0 / 2 / 0 | 88.9% | 88.9% | 50.0% | 61.1% |
| Q5 Role-specific questions | 4 / 6 / 6 / 2 / 0 / 0 | 4 / 8 / 4 / 1 / 1 / 0 | 88.9% | 88.9% | 55.6% | 66.7% |
| Q6 Understanding constructive feedback | 4 / 5 / 5 / 3 / 1 / 0 | 1 / 7 / 8 / 0 / 2 / 0 | 77.8% | 88.9% | 50.0% | 44.4% |
| Q7 Remembering roles in later sessions | 3 / 2 / 6 / 3 / 2 / 2 | 0 / 4 / 8 / 3 / 3 / 0 | 61.1% | 66.7% | 27.8% | 22.2% |
| Q8 Positive influence in later sessions | 3 / 5 / 5 / 5 / 0 / 0 | 1 / 6 / 7 / 3 / 1 / 0 | 72.2% | 77.8% | 44.4% | 38.9% |
| Q9 Presenters notice a difference | 4 / 5 / 7 / 0 / 2 / 0 | 5 / 8 / 3 / 1 / 1 / 0 | 88.9% | 88.9% | 50.0% | 72.2% |
| Q10 More specific and useful feedback | 4 / 6 / 5 / 2 / 1 / 0 | 2 / 6 / 7 / 1 / 2 / 0 | 83.3% | 83.3% | 55.6% | 44.4% |

</details>

_Source: aggregated feedbackr exports, 18 June and 4 December 2026; interim snapshot. Selected anonymous quotations illustrate the preliminary interpretation; no linked individual response records are included._

<!-- ROLE-CARDS-2026-COMPARISON:END -->

#### Original summer-term evaluation (June 2026)

<p>The figure below shows a clear support with 15 out of 17 students preferring the role-card format over the usual unstructured feedback format.</p>

{% include figure.liquid loading="lazy" path="assets/img/12_method_preference.png" title="Student preference for pitch feedback with role cards" class="img-fluid rounded z-depth-1 mb-4" %}

<details>
<summary><strong>Show detailed analysis of the survey results</strong></summary>

<p>The following summary plot shows how strongly the different survey items point in a positive direction.</p>

{% include figure.liquid loading="lazy" path="assets/img/03_positive_scale_summary.png" title="Positive response summary for the role-card feedback activity" class="img-fluid rounded z-depth-1 mb-4" %}

<p>The diverging positive-negative plot makes the balance of responses visible. It shows where the evidence is particularly strong and where the activity still leaves room for improvement. It shows both the positive signal and the critical/ambivalent responses in a transparent way.</p>

{% include figure.liquid loading="lazy" path="assets/img/08_diverging_positive_negative.png" title="Positive and negative response balance across role-card survey items" class="img-fluid rounded z-depth-1 mb-4" %}

<p>The stacked response distribution shows the full spread of answers for each item: it shows not just the positive tendency, but also how strongly or weakly students agreed across the different questions.</p>

{% include figure.liquid loading="lazy" path="assets/img/02_likert_stacked_percent.png" title="Distribution of student responses across survey items" class="img-fluid rounded z-depth-1 mb-4" %}

<p>The boxplot with individual response points (shown as an overlayed scatterplot) gives a more exploratory view of the data. It shows the median response, the spread of answers, and individual variation across items.</p>

{% include figure.liquid loading="lazy" path="assets/img/05_boxplot_jitter_combined.png" title="Response distribution with boxplots and individual response points" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Note: Q1–Q10 refer to the ten scaled survey items in the survey setup above. In brief: Q1 = task clarity, Q2 = livelier discussion, Q3 = more diverse feedback, Q4 = new perspectives, Q5 = role-specific questions, Q6 = constructive feedback, Q7 = later recall, Q8 = later influence, Q9 = perceived difference, Q10 = more specific/useful feedback.</p>

<p>The final plot summarizes recurring themes from the open responses. The thematic labels should be understood as interpretive codes rather than as separate survey answers. Several student comments touched on more than one theme, for example when a student described the role cards as giving more direction while also making it easier to start a discussion.</p>

{% include figure.liquid loading="lazy" path="assets/img/14_text_theme_counts.png" title="Themes in open student responses" class="img-fluid rounded z-depth-1 mb-4" %}

<p class="figure-note">Interpretation of the thematic labels: “New perspectives” refers to comments that the role cards helped students look at pitches from another stakeholder or role perspective. “Structure / direction” refers to comments that the cards made it clearer what to focus on when asking questions or giving feedback. “Better questions / feedback” summarizes comments about more constructive, more creative, or more diverse questions and comments. “Later influence” refers to statements that the role perspectives stayed in students’ minds during later presentation sessions. "Improvement suggestions" refers to comments that the role-card method could be further improved by using a larger and more varied set of cards, introducing the cards with a clearer example, and giving students not just one but a few sample questions so that their feedback becomes more varied and less repetitive.</p>

</details>

### General Management and Organization: Leadership Module

<div class="row align-items-start mt-3 mb-4 teaching-photo-document">
  <div class="col-12 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Leadership.jpg" title="Leadership Module Materials" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

In General Management and Organization / Unternehmensführung und Organisation, I developed a module on leadership and organization. One part of the module works with leadership profiles and the Blake and Mouton Managerial Grid. I intitally started with the existing material, but found it to be insufficient. There was only one leadership profile available, that was quite well rounded, so I added another one that shows that one can be succesfully leading a company with a different type of leadership as well. I also added a self-assessment questionnaire to make the material more relatable. In a further semester I refined the methodology to make it even more nuanced and show the students that someone that is classified as one type of leader might still behave differently in specific contexts.

Students first complete a self-assessment to reflect on their own leadership style. They then work with two leadership profiles and classify leadership behavior according to task orientation and people orientation. In groups, they identify patterns and clusters in the leadership behavior described in the case material.

At the end of the session, each group adds its results to a shared matrix on the blackboard. We then discuss the emerging clusters as a class: where do we see task-oriented behavior, where do we see people-oriented behavior, and what do the patterns tell us about leadership in practice? I also show a worked-out solution that I prepared myself. Often, the collective interpretation developed by the students comes very close to my own analysis, which creates a good basis for deeper discussion.

In the same module, I also introduce the Hersey and Blanchard model of situational leadership. I work through an example with the students and draw the logic of the model on the blackboard. This helps slow down the conceptual input and creates space for questions, interpretation, and discussion.

### General Management and Organization: Organizational Design Cases

<div class="row align-items-start mt-3 mb-4 teaching-photo-grid">
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/GMO_Organizational_Chart_Case_Angaben.jpg" title="Organizational Design Case Materials" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/GMO_Organizational_Chart.jpg" title="Organizational Design Case: Alphabet and Google Organizational Chart" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

For the topic of organizational design, the original material that was available when I started asked students to discuss the advantages and disadvantages of different forms of organizations. I carried this activity out, but on the written feedback I read that this was boring. In addition to that I thought it is not relevant to the task that they carry out for the case study where they need to classify the type of organization of the case (which means that there was a missalignement between learning outcome and teaching activities). Thus I set out and developed two case studies that allow students to practice drawing and interpreting organizational structures. It actually took two weeks time to research the respective companies and build the mini cases.

One of the cases focuses on Alphabet and Google. Students analyze the relationship between Alphabet as a holding company and Google as one of its core subsidiaries. They also examine matrix-like elements and other structural features within Google. The task is to draw an organizational chart based on the case description. One student group presents its solution at the board, and we discuss it as a class. I then redraw and refine the organizational structure together with the students. This format helps students see that organizational structures are rarely as clean and simple as textbook examples suggest.

A second case focuss on Soulbottles and its adoption of holacracy. I researched the central concepts of holacracy and prepared the case so that students can work with a less traditional organizational form. Students are asked to visualize the structure and logic of the organization. The case often leads to lively discussions, because holacracy challenges many assumptions about hierarchy, authority, roles, and decision-making.

### Gründungsgarage / Startup Garage: Business Model Development Workshop

<div class="row align-items-start mt-3 mb-4 teaching-photo-grid">
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/GG_Workshop.jpg" title="Gründungsgarage Business Model Workshop" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/UTrain_1.jpg" title="UTrain Business Model Workshop" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-4 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/UTrain_2.jpg" title="UTrain Business Model Canvas" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

As part of the Gründungsgarage / Startup Garage, I co-teach a workshop on business model development together with a colleague. The workshop uses the **Leap Game**, an interactive format that helps student startup teams develop and challenge their business model ideas.

The workshop starts with the formulation of a design challenge. Based on this challenge, students then work in teams and use a set of cards to expand, question, and refine their business model canvases. The logic of the workshop is based on the business model framework by Osterwalder and Pigneur, but the game format makes the process much more active and exploratory.

Student teams work in pairs of teams, go through different cards, and use them to identify assumptions, weak points, opportunities, and possible extensions of their business models. This creates many ideas in a short time and helps teams move beyond their first version of the business model.

At the end of the workshop, the teams work toward a clearer understanding of how their ventures could generate revenue. For some teams this is eye opening, because it is the first time they really think deeply about costs and profits. In any case the game makes business model development tangible, social, and iterative. The format has received positive feedback from students.

In addition to the business model development workshop, I also moderate the final pitch event of the Gründungsgarage / Startup Garage. The final pitches are the important culmination of the learning process: student teams translate what they worked on for a whole semester into an entrepreneurial narrative, present it to an external audience, respond to questions, and receive feedback from people connected to the startup ecosystem. Many successful startups have been founded through this program, which makes the final pitch event a meaningful moment where learning, entrepreneurial courage, and the wider startup community come together.

<div class="row align-items-start mt-3 mb-4 teaching-photo-grid teaching-photo-grid--wide">
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/20260129_Gründungsgarage_VolXXV_CH-191.jpg" title="Gründungsgarage Final Pitch Moderation" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/20260129_Gründungsgarage_VolXXV_CH-53.jpg" title="Gründungsgarage Final Pitch Presentation" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

<div class="row align-items-start mt-3 mb-4 teaching-photo-document teaching-photo-document--gg-group">
  <div class="col-12 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/20260129_Gründungsgarage_VolXXV_CH-224.jpg" title="Gründungsgarage Startup Community and Final Pitch Teams" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

<p class="photo-credit">Photo credit for the Gründungsgarage final pitch images: © Christof Hütter Fotografie.</p>


### Early Teaching Example: World Affairs Discussion Format


<div class="row align-items-start mt-3 mb-4 teaching-photo-grid">
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Early_Teaching_No28_Middle_School.JPG" title="Early Teaching in China: No. 28 Middle School" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Early_Teaching_No28_Middle_School2.JPG" title="Early Teaching in China: No. 28 Middle School Classroom" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Early_Teaching_Roleplay_and_World_Affairs1.JPG" title="Early Teaching in China: Role Play and Discussion" class="img-fluid rounded z-depth-1" %}

  </div>
  <div class="col-md-6 mb-3" markdown="1">

{% include figure.liquid loading="eager" path="assets/img/Early_Teaching_Roleplay_and_World_Affairs2.JPG" title="Early Teaching in China: World Affairs Discussion" class="img-fluid rounded z-depth-1" %}

  </div>
</div>

During my teaching year in China, I experimented with an alternative to traditional student presentations in English communication classes. Instead of asking students to give short monological presentations, I asked them to prepare a short opening statement on a topic from world affairs and then moderate a discussion with their classmates.

The aim was to move students from prepared speaking toward communicative action: asking questions, responding to others, guiding a conversation, and keeping a discussion alive. Together with my mother, who was an English teacher, I developed a simple grading rubric for this format and made the assessment criteria transparent to students. At the end, students also submitted a short reflective statement summarizing the discussion.

Looking back, this was one of my first experiences of aligning task, assessment, and learning outcome. The format worked very well and received positive feedback from students, because it allowed them to practice communication in a more authentic and interactive way than a traditional presentation format.



## Thesis Supervision

{% include figure.liquid loading="eager" path="assets/img/master_thesis_supervision.png" title="Thesis Supervision" class="img-fluid rounded z-depth-1 mb-4" %}

Thesis supervision is an important part of my teaching profile. I understand bachelor’s and master’s thesis supervision as a mentoring process in which students often make their first steps with scientific working.

Many students at this stage are still learning what it means to work scientifically: how to find good sources, how to distinguish description from analysis, how to build an argument, how to reflect critically, and how to handle uncertainty in a research process. 

For me, thesis supervision means helping students move from a first idea toward a clearly structured academic project. This includes an initial orientation, regular feedback checkings, methodological guidance, and encouragement.

My supervision activities include completed and ongoing theses at TU Graz and previous thesis-related guidance and assessment activities at UAS Technikum Wien. 
The table below includes publicly listed theses with catalogue links, as well as selected ongoing or recently completed supervision activities that are not yet listed in public repositories.


<div class="table-responsive" markdown="1">

| Level | Student | Title / Topic | Institution | Role | Status / Year |
|---|---|---|---|---|---|
| Bachelor thesis | Muhammad Musa Müller | Adoption digitaler Lernplattformen im regulierten öffentlichen Bildungssystem: Institutionelle Barrieren und Erfolgsfaktoren bei der Einführung | TU Graz | Supervisor | Ongoing |
| Master thesis | Michael Sanin | Fostering cooperative urban logistics hubs | TU Graz | Co-supervisor | Ongoing |
| Master thesis | Oana Emilia Bodirnea | Fostering cooperative urban logistics hubs | TU Graz | Co-supervisor | Ongoing |
| Master thesis | Anna-Caterina Amann | Fostering cooperative urban logistics hubs | TU Graz | Co-supervisor | Ongoing |
| Master thesis | Gregor Moritz | Konzept zur multidisziplinären Umsetzung von technologischen Innovationen bei voestalpine Tubulars | TU Graz | Co-supervisor | Ongoing |
| Master thesis | Sebastian Harringer | [Impact strategy optimization in the case of the Horizon Europe project EM-TECH](https://permalink.obvsg.at/AC17770060) | TU Graz | Co-supervisor | Published / 2026 |
| Master thesis | Robin Moroder | [Analysis of the methods and processes in the laboratories of the Andritz hydropower division](https://permalink.obvsg.at/AC17761794) | TU Graz | Co-supervisor | Published / 2025 |
| Bachelor thesis | Marius Vincent Schober | Geschäftsmodellmuster bei KI Startups im Bereich Bilderkennung und -verstehen | TU Graz | Supervisor | Completed / 2025 |
| Master thesis | Pradeep Anandrao Tuljapure | [Business model and market potential of second-life lithium-ion traction batteries in battery energy storage systems: a comprehensive analysis](https://permalink.obvsg.at/AC17523011) | TU Graz | Co-supervisor | Published / 2025 |
| Master thesis | Yvonne Richter | [Development of a method for the evaluation of antiestrogenic activity in wastewater samples indirectly with the T47D-KBluc estrogen assay](https://permalink.obvsg.at/AC17155395) | UAS Technikum Wien | Reviewer | Published / 2016 |
| Master thesis | Petra Antonia Deimbacher | [Vergleich von Bisphenol A und Bisphenol S bei ökotoxikologischen Testmethoden mit der Grünalgenart *Pseudokirchneriella subcapitata* und der Fischzelllinie RTgill-W1](https://permalink.obvsg.at/AC17164501) | UAS Technikum Wien | Reviewer | Published / 2016 |

</div>

<div class="mb-5"></div>

## Executive MBA: Digital Leadership - Green Microelectronics

As part of my teaching at TU Graz, I contribute to the Executive MBA in Digital and Green Transition. I teach within the modules **Digital & Green Economy** and **Digital Strategies & Business Modelling**. Digital and Green Economy focuses on the digital and green transformation, data-driven value creation, servitization, platform dynamics. Digital Strategies and Business Modelling focuses on value proposition, filling out their first business model canvas and learning about the 45 patterns of sustainable business models. I ask them to go out and search their for their own examples of the patterns they were assigned and then present them in class. We then work on a design challenge in small groups and identidy relevant patterns and build a prototype.

From a teaching perspective, I value the executive education setting because it combines conceptual input, case-based discussion, simulation-based learning, and transfer to participants’ own organizational contexts. Participants bring substantial professional experience, which makes it possible to connect theoretical frameworks directly to strategic transformation challenges.

## Business Model Lab: Sustainable Business Models

{% include figure.liquid loading="eager" path="assets/img/Workshop2.png" title="Business Model Lab Workshop" class="img-fluid rounded z-depth-1 mb-4" %}

In the **Business Model Lab**, I teach a workshop on sustainable business models for small and medium-sized enterprises. The format helps participants move from broad sustainability challenges toward concrete business model ideas and prototypes.

The workshop combines conceptual input on circular economy and sustainability with design thinking, sustainable business model patterns, prototyping, and work with the **Flourishing Business Model Canvas**. Participants use these tools to open up the solution space, develop initial ideas, and connect business model innovation with economic, environmental, and societal value creation.

<div class="participant-feedback" markdown="1">

**Participant feedback, anonymized:**

*“Thank you for the very inspiring workshop.”*

*“I was able to take away a great deal from the workshop on sustainable business models and am eager to apply it to my own business.”*

</div>

This informal feedback suggests that the workshop allowed participants to connect the content to their own professional contexts, entrepreneurial interests, and possible next steps.

From a teaching perspective, this format reflects how I like to work: conceptual orientation, structured creativity, hands-on development, visual tools, and reflection come together in one learning process. The aim is that participants leave with a more concrete understanding of sustainable business model innovation and with an initial prototype they can further develop.


## Assessment and Learning Outcomes

{% include figure.liquid loading="eager" path="assets/img/assessment.png" title="Assessment and Learning Outcomes" class="img-fluid rounded z-depth-1 mb-4" %}

Assessment is where I can see whether a learning activity has really worked. I prefer formats where students produce something concrete: an organizational chart, a poster, a business model canvas, a persona, a market-sizing calculation, a pitch, a business plan section, or a prototype.

These outputs are useful because we can actually look at them together. A group can explain why they chose a certain structure, why their market estimate makes sense, or why they framed a problem in a particular way. Another group may have solved the same task differently. This often leads to good discussions, because the differences become visible.

Rubrics are helpful here. I use them because students should know what I am looking at when I assess their work. In Entrepreneurship, the business plan rubric breaks the assessment down into parts such as the executive summary, product and USP, business model, market and competitor analysis, marketing plan, personnel plan, and financial plan. This gives student teams a clearer idea of what a convincing startup concept needs. It also helps when the teaching team or external startup guests discuss the quality of a business plan.

In General Management and Organization, I introduced a presentation rubric because I did not want presentations to be assessed only by general impression. The rubric makes it easier to talk about structure, clarity, argumentation, visual support, interaction with the audience, and professional delivery. Of course, judgement is still needed. But the criteria make it easier to explain why a presentation worked well or where it could become stronger.

My interest in transparent assessment goes back to my first teaching experience in China. As a final exam I set up role play scenarios. Students came in and could choose from different scenarios, then they had some minutes to prepare and would perform the play. I had set up an MS Excel file where I evaluated their fluency, the richnness of the vocabulary they used, and how well they responded on a score from 1-5. I put all of this into a formula to come up with a final grade. After these first exams I realized that I should restructure my whole teaching so that we work on exactly those learning outcomes, so that by the end of the semester they would do even better. Later during my time at UAS Technikum Wien in laboratory courses, I used entrance checks before students entered the laboratory. The idea was simple: students should come prepared, understand the theoretical background, and be ready to work safely and productively. I also developed an IMRAD-based rubric for laboratory reports. It gave students a clearer picture of what a scientific report should contain and gave me a better basis for feedback. Later, other lecturers also used this rubric.

Actually for me this approach came out of my own personal frustration. Nobody told me what exactly was expected, and then the only feedback I received was a grade and some red circles in my laboratory report, which left me guessing. To make this better I created these rubriques. My thought was: before a task, a rubrique tells students what matters. During the task, it helps them make decisions. After the task, it helps us talk about what already works and what still needs attention.

This is also how I understand learning outcomes. They should help me design tasks, choose assessment formats, and explain to students why we are doing a particular activity. When learning outcomes, classroom activities, and assessment fit together, students usually notice it. The course feels more coherent, and the work they produce becomes easier to discuss.

In the end, I want assessment to support the kind of learning I describe throughout this portfolio: structured enough to give orientation, open enough to allow different solutions, and concrete enough to connect theory with practice.

## Feedback and Evidence

Feedback is a useful development tool. It allows me to capture the **"intelligence" of all students** (picking their braines) and their creative ideas and therefore has the potential to bring ideas I might have never had. In the past, I have worked with oral feedback, institutional evaluation forms, written feedback, and informal student reflections. In the Entrepreneurship course, we actively ask students what their highlights were and what they would like to see more of. We do this orally, we ask questions to the group, and they respond, and we capture the feedback and ideas on paper and then see where we can make changes.

For myself, I try to translate feedback into concrete improvements. When feedback points to possible changes, I document it directly in my teaching materials (by adding a post-it note on the respective print-out) so that I have it ready when preparing the next course iteration.

Critical feedback is not always easy to handle for me, especially when I put a lot of effort into a course. This is an area that I am currently developing. I want to become better at distinguishing between individual opinions and recurring patterns, and at translating useful criticism into concrete improvements without taking every critical comment personally. For me, this is part of developing a more professional feedback culture: feedback should not only confirm what works, but also help identify where learning activities, instructions, materials, or assessment criteria can become clearer.

## Evidence of Teaching Development

The most important and influential task in my teaching development has been the gradual redesign of learning situations. Many of these changes started from concrete observations in class: moments where students seemed passive, where concepts remained too abstract, where feedback was too general, or where the connection between theory and application needed to become more visible.

Evidence of teaching development is found in the visible changes that I make to my teaching materials, classroom activities, assessment formats, and feedback practices over time. I try to observe what happens in a course, reflect on what supports or limits student learning, and then translate these observations into concrete design changes.

The following examples illustrate how my teaching has developed through this iterative process.

| Teaching context | Observation / challenge | Development made | Evidence of development |
|---|---|---|---|
| Entrepreneurship: Business Plan Module | The business plan topic can easily become input-heavy and document-oriented. Students may understand the structure, but not actively work with its logic. | I redesigned this part as a group puzzle. Student groups work on different sections of the business plan, identify key ideas, create visual summaries, and teach their section to their peers. | The session became more active and dialogical. Students produced visible outputs, discussed the meaning of different business plan sections, and took more ownership of the material. |
| Entrepreneurship: Promoter vs. Trustee | The distinction between entrepreneurial and administrative behavior was conceptually important, but rather abstract when taught mainly through theoretical input. | I introduced a role play in which students argue from the perspective of either a promoter or a trustee and then switch roles. | The concept became more embodied and easier to discuss. Students were able to experience the tension between both logics instead of only defining them. |
| Entrepreneurship: Market Sizing | Concepts such as PAM, TAM, SAM, SOM, market potential, and market volume can remain abstract if only explained verbally. Students need to distinguish similar terms and understand how they relate to the economic potential of a business idea. | I developed worksheets and matching exercises to help students apply and differentiate these concepts. | Students work more actively with the terminology and can better connect abstract market concepts with concrete reasoning about market size and business potential. |
| Entrepreneurship: Customer Segmentation and Target Customers | In the marketing part of the Entrepreneurship course, the outcomes of customer segmentation tasks were often unclear or too generic. Students could name broad customer groups, but it was more difficult for them to translate these segments into concrete target customer profiles, needs, pains, decision contexts, and implications for the business idea. | I introduced persona maps for B2C contexts and organizata maps for B2B contexts. These visual organizers help students describe customers more concretely and connect segmentation with customer needs, frustrations, decision-making processes, and value propositions. | The activity gives students a clearer structure for developing and presenting target customer profiles. It makes the outcome of customer segmentation more visible and discussable and helps connect abstract marketing concepts with the development of their own business ideas. |
| Entrepreneurship: Pitch Feedback | Feedback after student pitches can easily remain general, for example “good presentation” or “interesting idea,” without deeper stakeholder-specific reflection. | I developed role cards for pitch feedback. Students listen to pitches from specific perspectives such as investor, business angel, media reporter, rhetoric coach, or potential customer. | The feedback becomes more structured, more diverse, and more precise. The activity leads to richer audience questions and helps students understand that pitches are evaluated differently depending on stakeholder perspective. |
| Entrepreneurship: Design Thinking Session | Students benefit from experiencing an innovation process in a concrete and time-bounded way rather than only hearing about creativity, customer orientation, or prototyping in abstract terms. | I facilitate a Design Thinking session based on the Stanford d.school “Lunch Experience” materials and connect it to entrepreneurship, customer needs, prototyping, and feedback. | The activity gives students an embodied experience of an innovation process and helps them understand how user needs, ideation, prototyping, and feedback can support the development of business ideas. |
| General Management and Organization: Leadership Module | Leadership models can remain too schematic if students only hear definitions and see finished diagrams. | I introduced self-assessment, case-based leadership profiles, group classification work, and a shared blackboard matrix based on the Blake and Mouton Managerial Grid. | Students actively interpret leadership behavior, compare their classifications, and develop a collective understanding before seeing my worked-out solution. |
| General Management and Organization: Organizational Design | Organizational structures are often presented as clean textbook charts, while real organizations are more ambiguous and hybrid. | I developed case-based exercises on Alphabet/Google and Soulbottles/holacracy, in which students draw and discuss organizational structures themselves. | Students engage more critically with organizational forms and recognize that structures often require interpretation rather than simple reproduction. |
| General Management and Organization: Presentation Assessment | In General Management and Organization, student presentations needed to be assessed in a transparent and coherent way. Without a structured assessment instrument, important aspects such as structure, clarity, argumentation, visual support, and presentation performance can remain implicit. | I developed a presentation rubric for the course. The rubric supports the assessment of presentation-related learning outcomes and helps make expectations more explicit for students. | Assessment becomes more transparent and consistent. The rubric provides a clearer basis for grading and feedback and helps students understand what makes a presentation academically and professionally convincing. |
| Entrepreneurship: Business Plan Assessment | In Entrepreneurship, the written business plan is a central course output. Because several student teams develop different venture ideas, assessment needs to be coherent, comparable, and aligned with the intended learning outcomes of the course. | I developed a business plan rubric to assess the quality of student teams’ written outputs more systematically. The rubric supports the evaluation of the business idea, market analysis, business model logic, implementation planning, financial reasoning, and overall coherence. | The rubric creates a shared reference point for lecturers, students, and external startup guests involved in the course. It supports more consistent grading and gives students clearer orientation regarding the quality expectations for their business plans. |
| Gründungsgarage / Startup Garage: Business Model Development Workshop | Student startup teams often benefit from structured ways to question and extend their business model assumptions. | I co-teach a business model development workshop using the Leap Game, in which teams challenge each other’s business models through structured prompts and card-based interaction. | The format creates a highly interactive learning situation in which teams generate ideas, test assumptions, and move toward a clearer understanding of value creation and revenue logic. |

The common pattern that is visible across the above-mentioned examples: I try to move students from listening to concepts towards working with them. Of course students still need an introduction first so that they grasp methods and frameworks through examples. But I try to combine these inputs with activities that require students to apply, compare, visualize, discuss, evaluate, or create something new.

This is closely connected to my understanding of teaching as the design of learning spaces. A learning space becomes stronger when students have something to do, something to discuss, something to produce, and something to reflect on. Over time, I have therefore become more attentive to the material and social design of teaching: worksheets, role cards, canvases, blackboard structures, rubrics, peer feedback formats, and visible group outputs are not merely supporting materials. They shape how students interact with the content and with each other.


## Developing My Teaching Competence: From Experience to Professional Practice

When I first started teaching, I could not fully grasp teaching competence as a broad professional competence yet. In China, much of my teaching developed through experimentation. I had limited resources available, but I was young, confident, and willing to try things out. One of my first insights was that teaching becomes more meaningful when students are asked to actively work with knowledge.

An early example that resulted from this period was the discussion format on world affairs. Instead of asking students to give traditional presentations on freely chosen topics, as other lecturers had done in the past, I asked them to prepare a short opening statement on a current topic in world politics or current news and then moderate a discussion with their classmates. Together with my mother, who was an English teacher, I also developed my very first grading rubric for this format. Looking back, this was one of my first experiences of designing an assessment format around the actual communicative competence I wanted students to develop: leading a discussion, responding to others, moderating interaction, and reflecting afterwards.

At UAS Technikum Wien, I learned from colleagues, observed what I identified as good practice, and gradually developed my own approaches to laboratory teaching. I also made my first experiences with Moodle-based course organization, exam assessment, and developing teaching materials. Laboratory entrance tests and a structured rubric for laboratory reports helped me understand assessment not only as grading, but also as a way to clarify expectations, guide preparation, and support learning.

Since joining TU Graz, and especially through the Teaching Academy, I have become much more aware of the breadth of teaching competence. Good teaching requires disciplinary expertise, but it also requires didactic knowledge, social competence, communication skills, voice and speech technique, the ability to work with groups, the ability to design meaningful materials, assessment competence, and the capacity to reflect on and further develop one’s own teaching.

This understanding resonates with teaching competence models that describe professional teaching as a combination of values and attitudes, methodological and didactic abilities, contextual knowledge, and social and self-competence. The Teaching Competence Model for the Styrian Higher Education Area is helpful for me in this regard because it makes visible that professional teaching is not just a matter of methods. It also includes appreciation, empathy, diversity awareness, planning, assessment, communication, and self-reflection.

I recognize myself especially in the areas of appreciation and empathy, student-centeredness, diversity awareness, and the willingness to reflect on my own teaching. At the same time, the model also helps me identify areas for further development. For example, I would like to become more systematic in planning learning sequences, defining learning outcomes for individual sessions, and preparing materials that allow students to work more independently and actively. I also want to continue developing a more professional feedback culture by identifying patterns, distinguishing individual opinions from broader issues, and translating useful criticism into concrete improvements.

I also find the pragmatic model of teaching competence by Fleischmann, Jäger, and Strasser useful for my own reflection. It distinguishes between developing teaching concepts, implementing them, organizing teaching, and reflecting on and further developing teaching. This fits with my own development well. I understand teaching as a professional practice that includes the design of learning environments, the facilitation of classroom interaction, the organization of materials and learning processes, the transparent assessment of student outputs, and the continuous improvement of courses based on observation and feedback.

An important realization that I had in my current teaching is that structure creates a calm atmosphere. Structure does not mean controlling every moment of a session. It creates orientation and security, both for students and for myself. A clear structure makes it easier to open spaces for discussion, experimentation, group work, and student contributions.

This is why my focus has shifted more towards creating learning experiences. A good learning experience for me is a situation in which students do something with content. This could be moderating a discussion, classifying leadership behavior, drawing an organizational structure, developing a persona or organizata, estimating a market, prototyping an idea, giving feedback from a stakeholder perspective, or challenging a business model. These activities create moments that remain more memorable than pure explanation, because students connect concepts with action, interaction, and their own thinking.

Concerning my teaching style, I can say that it is an ongoing process. Slides still remain an important support structure for me, especially for orientation and timing. I also find that they give the class structure. However, I would like to move further toward more "open" teaching sequences, more work with blackboards, whiteboards, flipcharts and more movement in the room. I want to become less dependent on the lectern and the screen, and more able to generate structures together with students in the moment.

The Teaching Academy has strongly influenced this development. Some elements were already present in my teaching in an intuitive form. Through the Teaching Academy, I have gained language, frameworks, and concrete methods to develop them more consciously.

Looking ahead, I want to continue developing my teaching in three interconnected directions: more structured but flexible learning sequences, more systematic use of student feedback, and a stronger integration of Education for Sustainable Development into entrepreneurship, management, and sustainability education.

I also want to strengthen the connection between research and teaching wherever this is possible. For me, teaching becomes particularly alive when I can bring in questions, cases, uncertainties, or insights from my own research and professional work.

For me, developing teaching competence means moving from experience and intuition toward an evidence-informed and professionally grounded teaching practice, without losing the openness, presence, curiosity and responsiveness that make teaching alive.
## Professional Development in Teaching

{% include figure.liquid loading="eager" path="assets/img/professional_development.png" title="Professional Development in Teaching" class="img-fluid rounded z-depth-1 mb-4" %}

My teaching has developed in very different contexts: first through language teaching and intercultural classroom experiences, later through laboratory teaching, research seminars, problem-based learning, and today through entrepreneurship and management education.

Since joining TU Graz, I have taken a more systematic approach to developing my teaching. The TU Graz Teaching Academy and related higher education didactic training opportunities have helped me refine my teaching practice, become more attentive to classroom presence and interaction, make better use of digital tools, and think more carefully about how students learn.

Many of the changes I introduced in Entrepreneurship and General Management and Organization were influenced by my work in the TU Graz Teaching Academy. The programme has given me a structured space to think about teaching together with colleagues, try out new ideas, and reflect on my own classroom practice.

For myself, I have made it a principle to take at least one concrete idea from each didactic course I attend and implement it in one of my own courses. This has worked very well so far. Some ideas have influenced the structure of my sessions, others have changed how I use worksheets, role plays, blackboard work, peer feedback, assessment rubrics, digital tools, or active learning phases.

I especially value the courses on voice and speech training, interactive rhetoric, assessment, digital teaching, generative AI, and education for sustainable development. Some of these workshops helped me become more aware of classroom presence and communication. Others created space for critical reflection with colleagues, for example on the use of AI in teaching, course design, video-based teaching, or the question of how students can work more actively with complex problems.

I am currently completing the Expert Module of the TU Graz Teaching Academy. This module focuss on the documentation, further development, and visibility of professional teaching competence. As part of this process, I am developing this teaching portfolio as a reflective documentation of my teaching philosophy, teaching practice, assessment approaches, feedback culture, and future development goals.

In addition, I am preparing a contribution to the Teaching Community@TU Graz.

| Date / Status | Course / Activity | Level | Units |
|---|---|---:|---:|
| Ongoing | Teaching Expert Workshop | Expert | 16 |
| Ongoing | Teaching Portfolio Development | Expert | 30 |
| Planned / Ongoing | Contribution to Teaching Community@TU Graz | Expert | 30 |
| Ongoing | Body Language for Teaching (Körpersprache für die Lehre) | Advanced | 8 |
| 14.10.2026 | Supervising Academic Work: Writing Didactics and Plagiarism Prevention (Wissenschaftliche Arbeiten betreuen: Schreibdidaktik und Plagiatsprävention) | Advanced | 5 |
| 11.11.2025 | Integrating AI into Teaching (Introduction) | Advanced | 6 |
| 25.04.2025 | Higher Education Didactics 3: Teaching Behavior Training | Advanced | 16 |
| 02.04.2025 | Teaching for a Sustainable Future – Education for Sustainable Development (ESD) | Advanced | 14 |
| 20.02.2025 | Higher Education Didactics 3: Teaching with Digital Technologies | Advanced | 16 |
| 31.01.2025 | Speech Technique and Delivery for Teaching | Advanced | 8 |
| 16.01.2025 | Interactive Teaching Through Effective Rhetoric | Advanced | 16 |
| 04.11.2024 | Using Generative AI in Teaching: Potentials and Limitations | Advanced | 10 |
| 19.09.2024 | Navigating Diversity in the International Classroom | Advanced | 5 |
| 05.07.2024 | Voice and Speech Training for Teaching | Advanced | 8 |
| 09.05.2024 | Introduction to the TUbe Video Platform | Advanced | 4 |
| 25.04.2024 | Digitalization in Teaching | Advanced | 16 |
| 15.04.2024 | Competent Assessment | Advanced | 16 |
| 06.02.2024 | Higher Education Didactics 2: Delivering Effective Teaching Sessions | Foundational | 16 |
| 30.01.2024 | Teaching at TU Graz | Foundational | 8 |
| 10.01.2024 | Higher Education Didactics 1: Fundamentals of Teaching and Learning | Foundational | 16 |

<div class="mb-5"></div>
<p class="course-note">
  Ongoing and planned entries indicate activities not yet completed, including the Advanced course on body language and the Expert Module activities. The Expert Module comprises 76 work units in total: 16 units for the Teaching Expert Workshop, 30 units for the teaching portfolio and/or teaching project, and 30 units for a contribution to Teaching Community@TU Graz.
</p>



