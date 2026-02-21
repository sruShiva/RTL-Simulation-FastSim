# FastSim Research Paper

This directory contains the research paper for FastSim.

## Building the Paper

The paper is written in LaTeX. To compile:

```bash
pdflatex fastsim_paper.tex
bibtex fastsim_paper  # If using bibliography
pdflatex fastsim_paper.tex
pdflatex fastsim_paper.tex
```

Or use a LaTeX editor like Overleaf, TeXShop, or TeXworks.

## Paper Structure

- **Abstract**: Summary of problem, approach, and results
- **Introduction**: Motivation and problem statement
- **Related Work**: Incremental compilation, GPU simulation, RTL compilation
- **Approach**: Module hashing, caching, dependency tracking
- **Implementation**: System architecture and components
- **Evaluation**: Experimental setup and results
- **Discussion**: Challenges and insights
- **Future Work**: Potential improvements
- **Conclusion**: Summary and impact

## Target Venues

- Workshop on Hardware and Architectural Support for Security and Privacy (HASP)
- International Conference on Computer-Aided Design (ICCAD) - Workshop track
- Design Automation Conference (DAC) - Research track
- IEEE Computer Architecture Letters (for shorter version)

