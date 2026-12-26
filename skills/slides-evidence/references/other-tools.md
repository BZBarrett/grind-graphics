# Assertion and evidence in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{helvet}
\definecolor{page}{HTML}{FFFFFF}
\definecolor{ink}{HTML}{1C2430}
\definecolor{quiet}{HTML}{5B6573}
\definecolor{panel}{HTML}{F1F4F6}
\definecolor{accent}{HTML}{0B7A75}
\definecolor{strong}{HTML}{0B7A75}
\definecolor{titlecolor}{HTML}{1C2430}
\definecolor{onaccent}{HTML}{FFFFFF}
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
$body-bg: #FFFFFF;
$body-color: #1C2430;
$link-color: #0B7A75;
$font-family-sans-serif: 'Arial', sans-serif;
$presentation-heading-font: 'Arial', sans-serif;
$presentation-heading-color: #1C2430;
$presentation-heading-font-weight: bold;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #0B7A75; }
.reveal .panel { background: #F1F4F6; padding: .6em .8em; }
.reveal .source { color: #5B6573; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FFFFFF; color: #1C2430; font-family: 'Arial', sans-serif; font-size: 28px; padding: 60px 67px; }
  h1, h2 { font-family: 'Arial', sans-serif; font-weight: bold; text-transform: none; color: #1C2430; }
  h2 { font-size: 43px; }
  strong { color: #0B7A75; }
  section::after { color: #5B6573; }
  blockquote { background: #F1F4F6; border: 0; padding: .6em .8em; color: #1C2430; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
