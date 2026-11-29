---
title: "Making NHL '95 a little more playable"
name: "NHL '95 Player Stats"
cover: "/assets/nhl-95/nhl-95-site.jpg"
type: side
year: 2017
displayYear: "Circa 2017"
sortYear: 2017
role: "Designer & Developer"
link: "https://nhl-95.com/"
skills: ["UX Design", "Information Design", "Front-End Development"]
summary: "A simple companion website that makes player ratings easier to access in a classic Sega Genesis hockey game."
order: 4
---

<figure class="cs-figure cs-figure--wide">
  <img src="/assets/nhl-95/nhl-95-site.jpg" alt="The NHL 95 Player Stats home page: a grid of team logos and names">
  <figcaption>The site's home page: every team in the game.</figcaption>
</figure>

## A better way to build a team

While working at Timberland, a few of us regularly played NHL '95 on my Sega Genesis. Player ratings have a meaningful impact on how the game plays, but they're cumbersome to access during a game, and some aren't exposed at all.

The still-active NHL '95 online community had extracted every player's ratings directly from the game data. I saw an opportunity to make that information more useful.

## Starting with a spreadsheet

I organized the data into a shared Google Sheet, making every player and rating searchable, filterable, and color-coded to make strengths and weaknesses immediately apparent.

<figure class="cs-figure">
  <img src="/assets/nhl-95/nhl-95-spreadsheet.jpg" alt="The shared Google Sheet of NHL '95 player stats: team, number and name frozen on the left, then position, handedness and ratings in colour-coded columns">
  <figcaption>The shared sheet.</figcaption>
</figure>

We started using it during games to make substitutions, experiment with line combinations, and make more informed coaching decisions. It added another dimension to a game we'd already played countless times.

## Making it more accessible

The spreadsheet worked well enough on a computer, but wasn't particularly easy to use on a phone. I built a lightweight, responsive website from scratch using HTML, CSS, and PHP, organizing the core player ratings into easily accessible team rosters.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/nhl-95/nhl-95-team.jpg" alt="The Hartford Whalers page on desktop: the team logo above a roster table with each player's position, handedness and ratings">
    <img src="/assets/nhl-95/nhl-95-team-mobile.jpg" alt="The same Hartford Whalers page on a phone: a back link, the team logo and the roster table, with star players' rows highlighted">
  </div>
  <figcaption>A team page on desktop and on a phone.</figcaption>
</figure>

I made it publicly available for anyone else who might find it useful.

## An unexpected audience

Some time later, I let the domain registration lapse. Strangers started reaching out on Twitter asking me to bring the site back.

What began as a spreadsheet for a few coworkers had quietly found an audience of its own. I renewed the domain, and the site remains online today.

It was a small but lasting reminder that making something useful doesn't have to be complicated.

[Visit nhl-95.com](https://nhl-95.com/)
