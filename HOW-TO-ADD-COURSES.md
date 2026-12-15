# How to add a course and lessons (Learn Textile)

The **Learn Textile** menu shows your courses. Each course has lessons.
Each lesson page shows your YouTube video and the written script underneath.

There are two folders:

- `_courses` : one file for each course (the course's name and description)
- `_lessons` : one folder for each course, with one file for each lesson

Until you add a course, the Learn Textile page says "The first course is coming soon".

---

## Step 1: Create a course (do this once per course)

1. On GitHub, open the `_courses` folder and click **Add file > Create new file**.
2. Name the file with short words and dashes, for example `fabric-basics.md`.
   This name becomes the web address: `textile2business.com/learn/fabric-basics/`
3. Paste this, then change the words:

```
---
title: "Fabric Basics"
description: "One or two sentences about what students will learn."
order: 1
level: "Beginner"
playlist: "https://www.youtube.com/playlist?list=PASTE-YOUR-PLAYLIST"
---
```

- `order` sets the position on the Learn Textile page (1 comes first).
- `level` and `playlist` are optional. Leave them as `""` if you don't need them.

4. Click **Commit changes**.

## Step 2: Add a lesson (do this for every video)

1. Open the `_lessons` folder and click **Add file > Create new file**.
2. Type the course file name, then a slash, then the lesson name. For example:
   `fabric-basics/01-what-is-cotton.md`
   (Typing the `/` makes the folder automatically.)
3. Paste this, then change the words:

```
---
title: "What is cotton?"
course: fabric-basics
lesson: 1
youtube: "https://www.youtube.com/watch?v=YOUR-VIDEO-ID"
duration: "12 min"
summary: "One sentence about this lesson."
---
Paste the full script of your video here.

## Subheading

More of the script...
```

- `course` must be **exactly** the course file name without `.md` (here: `fabric-basics`).
- `lesson` is the lesson number. Lessons are listed in this order, with Previous/Next buttons.
- `youtube`: copy the link from YouTube's **Share** button and paste it. Any normal YouTube link works.
- `duration` and `summary` are optional.

4. Click **Commit changes**. The site updates by itself in about a minute.

## Writing tips

- `## ` at the start of a line makes a subheading.
- `**word**` makes a word bold.
- A line starting with `- ` makes a bullet point.
- Leave an empty line between paragraphs.

## Hide something

Add the line `published: false` under the first `---` to hide a course or lesson. Delete that line to show it again.

## Example files

There is a hidden example in `_courses/example-course.md` and `_lessons/example-course/01-example-lesson.md`.
You can copy them. They stay hidden because they have `published: false`.

## Pictures in lessons

Every lesson has 3-4 of our own teaching pictures (diagrams), saved in `assets/learn/<course>/`.
They are drawn by small Python scripts (`.github/scripts/lesson_figures.py` has the shared style and icons;
`.github/scripts/lesson_figs/` has one script per lesson). We never copy photos from other websites.

- Top picture: add `image: /assets/learn/textile-basics/01-picture.jpg` to the front matter. It shows at the top
  of the lesson (only while the lesson has no YouTube video) and is used when the lesson is shared on social media.
- Picture inside the text, with a caption:

```
<figure class="lesson-fig"><img src="/assets/learn/textile-basics/01-picture.svg" alt="What the picture shows" loading="lazy"><figcaption>Short caption.</figcaption></figure>
```

You can also upload your own photo (for example a factory photo you took) into `assets/learn/` and use its name in the same line.
