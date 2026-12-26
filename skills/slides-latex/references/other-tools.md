# LaTeX talk in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usefonttheme{serif}
\definecolor{page}{HTML}{FAFAFA}
\definecolor{ink}{HTML}{23373B}
\definecolor{quiet}{HTML}{56666A}
\definecolor{panel}{HTML}{ECEFEF}
\definecolor{accent}{HTML}{C5571B}
\definecolor{strong}{HTML}{23373B}
\definecolor{band}{HTML}{23373B}
\definecolor{titlecolor}{HTML}{FFFFFF}
\definecolor{onaccent}{HTML}{FFFFFF}
\setbeamercolor{background canvas}{bg=page}
\setbeamercolor{normal text}{fg=ink}
\setbeamercolor{frametitle}{fg=titlecolor,bg=band}
\setbeamercolor{title}{fg=ink}
\setbeamercolor{structure}{fg=strong}
\setbeamercolor{alerted text}{fg=strong}
\setbeamercolor{block title}{fg=onaccent,bg=accent}
\setbeamercolor{block body}{fg=ink,bg=panel}
\setbeamerfont{frametitle}{size=\Large,family=\rmfamily,series=\mdseries}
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
$body-bg: #FAFAFA;
$body-color: #23373B;
$link-color: #23373B;
$font-family-sans-serif: 'Cambria', serif;
$presentation-heading-font: 'Cambria', serif;
$presentation-heading-color: #23373B;
$presentation-heading-font-weight: normal;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: none; }
.reveal strong { color: #23373B; }
.reveal .panel { background: #ECEFEF; padding: .6em .8em; }
.reveal .source { color: #56666A; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #FAFAFA; color: #23373B; font-family: 'Cambria', serif; font-size: 28px; padding: 60px 67px; }
  h1, h2 { font-family: 'Cambria', serif; font-weight: normal; text-transform: none; color: #23373B; }
  h2 { font-size: 40px; }
  strong { color: #23373B; }
  section::after { color: #56666A; }
  blockquote { background: #ECEFEF; border: 0; padding: .6em .8em; color: #23373B; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
