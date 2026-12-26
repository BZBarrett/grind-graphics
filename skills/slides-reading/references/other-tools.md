# Humanities reading in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usefonttheme{serif}
\definecolor{page}{HTML}{FBF7EF}
\definecolor{ink}{HTML}{2E251C}
\definecolor{quiet}{HTML}{6E6154}
\definecolor{panel}{HTML}{F1E9DA}
\definecolor{accent}{HTML}{7A2E2A}
\definecolor{strong}{HTML}{7A2E2A}
\definecolor{titlecolor}{HTML}{2E251C}
\definecolor{onaccent}{HTML}{FFFFFF}
\setbeamercolor{background canvas}{bg=page}
\setbeamercolor{normal text}{fg=ink}
\setbeamercolor{frametitle}{fg=titlecolor}
\setbeamercolor{title}{fg=ink}
\setbeamercolor{structure}{fg=strong}
\setbeamercolor{alerted text}{fg=strong}
\setbeamercolor{block title}{fg=onaccent,bg=accent}
\setbeamercolor{block body}{fg=ink,bg=panel}
\setbeamerfont{frametitle}{size=\Large,family=\rmfamily,series=\mdseries}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}{\hfill\color{quiet}\small\insertframenumber\hspace{1em}\vspace{.7em}}
\setbeamersize{text margin left=1.13cm,text margin right=1.13cm}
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
$body-bg: #FBF7EF;
$body-color: #2E251C;
$link-color: #7A2E2A;
$font-family-sans-serif: 'Cambria', serif;
$presentation-heading-font: 'Bookman Old Style', serif;
$presentation-heading-color: #2E251C;
$presentation-heading-font-weight: normal;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: center; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #7A2E2A; }
.reveal .panel { background: #F1E9DA; padding: .6em .8em; }
.reveal .source { color: #6E6154; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FBF7EF; color: #2E251C; font-family: 'Cambria', serif; font-size: 28px; padding: 60px 115px; }
  h1, h2 { font-family: 'Bookman Old Style', serif; font-weight: normal; text-transform: none; color: #2E251C; }
  h2 { font-size: 43px; }
  strong { color: #7A2E2A; }
  section::after { color: #6E6154; }
  blockquote { background: #F1E9DA; border: 0; padding: .6em .8em; color: #2E251C; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
