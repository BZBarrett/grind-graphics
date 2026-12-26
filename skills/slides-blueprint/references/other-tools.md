# Blueprint in other slide tools

The same colors and fonts, set once at the top. These cover color and type. Follow SKILL.md for the layouts.

## Beamer

```latex
\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{helvet}
\definecolor{page}{HTML}{153E75}
\definecolor{ink}{HTML}{FFFFFF}
\definecolor{quiet}{HTML}{BCD2EC}
\definecolor{panel}{HTML}{1B4A89}
\definecolor{accent}{HTML}{FFD84D}
\definecolor{strong}{HTML}{FFD84D}
\definecolor{titlecolor}{HTML}{FFFFFF}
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
$body-bg: #153E75;
$body-color: #FFFFFF;
$link-color: #FFD84D;
$font-family-sans-serif: 'Arial', sans-serif;
$presentation-heading-font: 'Courier New', monospace;
$presentation-heading-color: #FFFFFF;
$presentation-heading-font-weight: bold;
$presentation-font-size-root: 32px;
$presentation-h2-font-size: 1.5em;
/*-- scss:rules --*/
.reveal .slides { text-align: left; }
.reveal h2 { text-transform: uppercase; }
.reveal strong { color: #FFD84D; }
.reveal .panel { background: #1B4A89; padding: .6em .8em; }
.reveal .source { color: #BCD2EC; font-size: .6em; }
```

## Marp

Put this at the top of the Markdown file.

```markdown
---
marp: true
size: 16:9
paginate: true
style: |
  section { background: #153E75; color: #FFFFFF; font-family: 'Arial', sans-serif; font-size: 28px; padding: 60px 67px; }
  h1, h2 { font-family: 'Courier New', monospace; font-weight: bold; text-transform: uppercase; color: #FFFFFF; }
  h2 { font-size: 37px; }
  strong { color: #FFD84D; }
  section::after { color: #BCD2EC; }
  blockquote { background: #1B4A89; border: 0; padding: .6em .8em; color: #FFFFFF; }
---
```

## Google Slides and Keynote

Open or import the .pptx from this skill. In Google Slides check Cambria and Calibri after import, because it may swap fonts.
