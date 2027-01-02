---
title: "The colour that lies"
course: ai-future-textiles
lesson: 5
youtube: ""
duration: "6 min"
image: /assets/learn/ai-future-textiles/05-hero.jpg
image_alt: "One cloth, dark where it is wet and light where it is dry"
summary: "Wet fabric never shows its true colour. See how AI predicts the dry shade before the dyeing is finished, and try the same experiment with a cotton cloth and a glass of water."
---
*2035. Shirt Zero was dyed once. Only once. No second try, no correction, no angry phone call about the shade. The dye master looked at the wet cloth, looked at the screen, and said: it is wrong now, but it will be right tomorrow.*

That is imagination. But the problem behind it ruins fabric somewhere in the world every day.

Hello and welcome back to The Thinking Thread. Today we go into the dye house, where the eye is a liar.

## Why wet cloth lies

Spill water on a light blue shirt. The wet spot turns darker. When it dries, the spot disappears. The dye did not change. The water changed how light travels through the cloth.

For a dyer this is a daily headache. The fabric is wet when it comes out of the machine, but the customer will judge it dry. If you wait until it is dry to check the colour, a long length of fabric may already be dyed in the wrong shade. Then it must be corrected or sold cheaply, and every correction uses more water, heat and chemicals.

Experienced dyers learn to see through the lie. It takes years, and each colour lies in a different way.

## The evidence

In 2025 Warren Jasper of North Carolina State University and co-author Samuel Jasper published a study on exactly this problem. They measured 763 fabric samples, wet and dry. Then they trained five kinds of machine learning model to look at the wet colour and predict the dry one.

To understand the result you need one number, called **Delta E**. It measures the distance between two colours. Zero means they are identical. In this study's press release, anything above about 0.8 to 1.0 is described as outside what textiles normally accept.

<figure class="lesson-fig"><img src="/assets/learn/ai-future-textiles/05-deltae.svg" alt="Colour error in Delta E: neural network median 0.7, other machine learning models 1.1 to 1.6, method without machine learning up to 13.8. The usual limit is about 1" loading="lazy" width="1200" height="675"><figcaption>Smaller is better. Only the neural network came in under the usual limit.</figcaption></figure>

The best model, a neural network, had a typical error of 0.7. The other learning models were between 1.1 and 1.6. The simple method without machine learning was wrong by as much as 13.8, which anyone could see from across the room.

A second team, in 2024, went one step earlier. They used factory data to predict the final colour from the **recipe**: the dyes, the other ingredients and the process settings. Their average error was 1.73. That is useful for a first guess, but it is not good enough to remove the human check.

So the closer you are to the finished cloth, the better the prediction. That makes sense. Predicting tomorrow's weather is easier than predicting next month's.

## The Reality Meter

<figure class="lesson-fig"><img src="/assets/learn/ai-future-textiles/05-meter.svg" alt="Reality Meter for AI colour prediction: level 2, in a lab" loading="lazy" width="1200" height="675"><figcaption>AI prediction of the final shade scores 2 out of 5.</figcaption></figure>

We give these two studies **level 2, in a lab**. One used factory data, which is a good sign. But neither source reports the model running a dye house day after day. Ordinary colour-matching software has been used in mills for a long time, and this is the next step beyond it.

There is one more limit. The researchers say that the lie changes from colour to colour, so what the model learns from blue does not simply transfer to red. A mill would need examples from its own fabrics, its own dyes and its own machines.

## Try it yourself: catch the lie

You need an old cotton cloth, a glass of water and your phone.

1. Put the cloth near a window. Photograph it dry.
2. Wet one half. Photograph it again in the same place.
3. Before it dries, choose the dry colour from a paint chart, or from coloured pencils. Write it down.
4. Let it dry and compare.
5. Repeat with a different colour. Was your second guess better?

If your second guess improved, you have just been trained. That is all machine learning is: guess, check, adjust, with more patience than any of us have.

Film this one. The moment the dry colour appears makes a lovely time-lapse.

## The view from Bangladesh

Every dye house in Gazipur already creates the data for this. Recipes, temperatures, times and final shade readings pass through the lab each day. Often they stay on paper, or in the memory of one dye master.

Here is a first step that costs almost nothing. For each batch, keep four things in one spreadsheet: the recipe, the process settings, the wet reading and the dry reading. Do it for six months. Even if you never buy an AI system, you will start to see why the blues go wrong in the rainy season.

And keep your dye master close. The model learns from good decisions, and that person made them.

## What do you predict?

When the dye master says yes and the computer says no, who should win? Tell us in the comments.

## Key points

- Wet fabric looks darker, so colour checks during dyeing can mislead.
- A neural network predicted the dry colour with a typical error of 0.7 Delta E.
- Predicting from the recipe alone is harder, with an average error of 1.73 in one study.
- Start collecting clean batch records now. They are the raw material of AI.

**Next lesson:** The machine that never blinks.

## Sources

- [AI can help cut down on waste, improve quality in dyed fabrics (NC State University, June 2025)](https://news.ncsu.edu/2025/06/ai-can-help-cut-down-on-waste-improve-quality-in-dyed-fabrics/)
- [Leveraging multi-output modelling for CIELAB towards sustainable textile dyeing (Chen and others, Autonomous Intelligent Systems, 2024)](https://link.springer.com/article/10.1007/s43684-024-00076-8)
