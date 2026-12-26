# Thesis defense in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{helvet}
\definecolor{page}{HTML}{FFFFFF}
\definecolor{ink}{HTML}{1D2F4F}
\definecolor{quiet}{HTML}{5A6880}
\definecolor{panel}{HTML}{EEF2F7}
\definecolor{accent}{HTML}{B5892E}
\definecolor{strong}{HTML}{1D2F4F}
\definecolor{titlecolor}{HTML}{1D2F4F}
\definecolor{onaccent}{HTML}{111111}
\setbeamercolor{background canvas}{bg=page}
\setbeamercolor{normal text}{fg=ink}
\setbeamercolor{frametitle}{fg=titlecolor}
\setbeamercolor{title}{fg=ink}
\setbeamercolor{structure}{fg=strong}
\setbeamercolor{alerted text}{fg=strong}
\setbeamercolor{block title}{fg=onaccent,bg=accent}
\setbeamercolor{block body}{fg=ink,bg=panel}
\setbeamerfont{frametitle}{size=\Large,family=\rmfamily,series=\bfseries}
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
$body-bg: #FFFFFF;
$body-color: #1D2F4F;
$link-color: #1D2F4F;
$font-family-sans-serif: 'Calibri', sans-serif;
$presentation-heading-font: 'Cambria', serif;
$presentation-heading-color: #1D2F4F;
$presentation-heading-font-weight: bold;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #1D2F4F; }
.reveal .panel { background: #EEF2F7; padding: .6em .8em; }
.reveal .source { color: #5A6880; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FFFFFF; color: #1D2F4F; font-family: 'Calibri', sans-serif; font-size: 28px; padding: 60px 67px; }
  h1, h2 { font-family: 'Cambria', serif; font-weight: bold; text-transform: none; color: #1D2F4F; }
  h2 { font-size: 43px; }
  strong { color: #1D2F4F; }
  section::after { color: #5A6880; }
  blockquote { background: #EEF2F7; border: 0; padding: .6em .8em; color: #1D2F4F; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
