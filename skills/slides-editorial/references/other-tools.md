# Editorial in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{helvet}
\definecolor{page}{HTML}{FFFFFF}
\definecolor{ink}{HTML}{20201F}
\definecolor{quiet}{HTML}{66625E}
\definecolor{panel}{HTML}{F7EFEC}
\definecolor{accent}{HTML}{A63D2F}
\definecolor{strong}{HTML}{A63D2F}
\definecolor{titlecolor}{HTML}{20201F}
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
\setbeamersize{text margin left=0.80cm,text margin right=0.80cm}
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
$body-color: #20201F;
$link-color: #A63D2F;
$font-family-sans-serif: 'Calibri', sans-serif;
$presentation-heading-font: 'Georgia', serif;
$presentation-heading-color: #20201F;
$presentation-heading-font-weight: normal;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #A63D2F; }
.reveal .panel { background: #F7EFEC; padding: .6em .8em; }
.reveal .source { color: #66625E; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FFFFFF; color: #20201F; font-family: 'Calibri', sans-serif; font-size: 28px; padding: 60px 82px; }
  h1, h2 { font-family: 'Georgia', serif; font-weight: normal; text-transform: none; color: #20201F; }
  h2 { font-size: 48px; }
  strong { color: #A63D2F; }
  section::after { color: #66625E; }
  blockquote { background: #F7EFEC; border: 0; padding: .6em .8em; color: #20201F; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
