# Chalkboard in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{helvet}
\definecolor{page}{HTML}{22382F}
\definecolor{ink}{HTML}{F3F1E6}
\definecolor{quiet}{HTML}{C0CDBF}
\definecolor{panel}{HTML}{2C463B}
\definecolor{accent}{HTML}{F6D76B}
\definecolor{strong}{HTML}{F6D76B}
\definecolor{titlecolor}{HTML}{F3F1E6}
\definecolor{onaccent}{HTML}{111111}
\setbeamercolor{background canvas}{bg=page}
\setbeamercolor{normal text}{fg=ink}
\setbeamercolor{frametitle}{fg=titlecolor}
\setbeamercolor{title}{fg=ink}
\setbeamercolor{structure}{fg=strong}
\setbeamercolor{alerted text}{fg=strong}
\setbeamercolor{block title}{fg=onaccent,bg=accent}
\setbeamercolor{block body}{fg=ink,bg=panel}
\setbeamerfont{frametitle}{size=\Large,series=\bfseries}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}{\hfill\color{quiet}\small\insertframenumber\hspace{1em}\vspace{.7em}}
\setbeamersize{text margin left=0.66cm,text margin right=0.66cm}
\title{Your title}
\author{Speaker}
\institute{Affiliation}
\date{Event, date}
\begin{document}
\begin{frame}[plain]\titlepage\end{frame}
\begin{frame}{The title states the message in one sentence}
  \begin{columns}
    \column{.62\textwidth} % \includegraphics[width=\linewidth]{figure}
    \column{.34\textwidth}\begin{block}{What to see}One short sentence.\end{block}
  \end{columns}
  \note{What you say.}
\end{frame}
\end{document}
```

## Quarto revealjs

Save as `style.scss` and set `format: revealjs: theme: [default, style.scss]`.

```scss
/*-- scss:defaults --*/
$body-bg: #22382F;
$body-color: #F3F1E6;
$link-color: #F6D76B;
$font-family-sans-serif: 'Comic Sans MS', cursive;
$presentation-heading-font: 'Comic Sans MS', cursive;
$presentation-heading-color: #F3F1E6;
$presentation-heading-font-weight: bold;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #F6D76B; }
.reveal .panel { background: #2C463B; padding: .6em .8em; }
.reveal .source { color: #C0CDBF; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #22382F; color: #F3F1E6; font-family: 'Comic Sans MS', cursive; font-size: 28px; padding: 60px 67px; }
  h1, h2 { font-family: 'Comic Sans MS', cursive; font-weight: bold; text-transform: none; color: #F3F1E6; }
  h2 { font-size: 43px; }
  strong { color: #F6D76B; }
  section::after { color: #C0CDBF; }
  blockquote { background: #2C463B; border: 0; padding: .6em .8em; color: #F3F1E6; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
