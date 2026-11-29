---
title: "A simple way to see every NHL '95 player's stats"
name: "NHL '95 Player Stats"
cover: "/assets/nhl-95/nhl-95-site.jpg"
type: side
year: 2017
displayYear: "2016-2017"
sortYear: 2017
role: "Designer & Developer"
link: "https://nhl-95.com/"
skills: ["UX Design", "Information Design", "Front-End Development"]
summary: "A spreadsheet, then a small website, that shows NHL '95's player stats, including the ones the game hides, so we could build lines mid-game."
order: 4
---

At Timberland, a few of us played NHL '95 on my Sega Genesis, on a small tube TV. The player stats matter a lot in that game, but they're hard to find and hard to read, and some are hidden entirely. The NHL '95 online community, still playing and running tournaments, had exported every player's ratings. I turned that export into something we could use in the middle of a game: first a spreadsheet, then a website.

## The spreadsheet

The community's file was a sprawling workbook of about 22 sheets, with ratings on several scales at once: values from 0 to 6, letter grades, 0 to 99 estimates, and sheets that repeated each other with slightly different columns. Everything was in there, and you couldn't find anything during a game.

I cut it down to one sheet: 618 players across 26 teams, all on one 0 to 99 scale. Team, number and name stay frozen on the left, every column filters, star players are marked, and which way a player shoots has its own column. The ratings are colour-coded so strong and weak spots read at a glance, and I added a team rating and a few composite ratings of my own, like an offensive overall.

<figure class="cs-figure">
  <img src="/assets/nhl-95/nhl-95-spreadsheet.jpg" alt="The shared Google Sheet of NHL '95 player stats: team, number and name frozen on the left, then position, handedness and ratings in colour-coded columns">
  <figcaption>The shared sheet: one row per player, one scale, colour-coded.</figcaption>
</figure>

We used it mid-game to make substitutions and to build lines the way real coaches do, like putting a left-handed shooter on the right wing, and moving better players onto the one line we actually played. It made the game feel like managing a team instead of playing the default lines.

## The website

The sheet wasn't great on a phone, so a few months later I hand-coded a small responsive site in HTML, CSS and PHP: every team, then each team's roster with the in-game stats. The deeper stats from the sheet never made it onto the site. It's very much a site of its time.

<figure class="cs-figure cs-figure--two-up">
  <div class="cs-figure__pair">
    <img src="/assets/nhl-95/nhl-95-site.jpg" alt="The NHL 95 Player Stats home page: a grid of team logos and names">
    <img src="/assets/nhl-95/nhl-95-team.jpg" alt="The Hartford Whalers page: the team logo above a roster table with each player's position, handedness and ratings">
  </div>
  <figcaption>The site: pick a team, then read its roster.</figcaption>
</figure>

## Where it stands

When the domain registration lapsed, strangers messaged me on Twitter asking for the site back. People I'd never met had found it and were using it to play. I renewed it, set it to auto-renew, and it's still up. I don't know how many people use it.

## What I learned

You can just make things, and you can just fix things. Small improvements nobody asked for find their people. If I rebuilt it today, I'd put the hidden stats on the site and do a lot more with it.
