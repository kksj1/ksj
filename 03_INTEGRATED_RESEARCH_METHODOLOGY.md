# Integrated Research Methodology & Team Coordination Framework
## Cross-Regional Transformer Paper Project

**Version**: 1.0
**Date**: 2026-01-15
**Agent**: Design Team
**Status**: Master Framework Document

---

## 1. Research Vision Statement

This study investigates **cross-regional generalization** of Transformer models in building energy forecasting by applying a US-trained model to Korean building data in a **model-fixed, data-varying experimental design**, with the goal of understanding how **data characteristics** (rather than model architecture) determine forecasting performance.

**Key Insight**: By holding the model constant and varying only the data, we isolate data complexity as the primary explanatory variable for performance differences.

---

## 2. Overall Research Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                      RESEARCH FOUNDATION                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │  Research    │  │ Experimental │  │ Methodology  │        │
│  │  Questions   │──│  Protocol    │──│  Framework   │        │
│  │  (RQ1-RQ3)   │  │ (Model-Fixed)│  │ (5-Phase)    │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│         │                  │                  │                │
│         └──────────────────┴──────────────────┘                │
│                            │                                   │
└────────────────────────────┼───────────────────────────────────┘
                             │
                    ┌────────▼────────┐
                    │   ORCHESTRATOR   │
                    │  (Coordination)  │
                    └────────┬─────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│ RESEARCH TEAM │───▶│ DEVELOPMENT   │───▶│ VALIDATION    │
│ (Theory)      │    │ TEAM (Code)   │    │ TEAM (Check)  │
└───────────────┘    └───────────────┘    └───────┬───────┘
                                                   │
                                                   ▼
                                           ┌───────────────┐
                                           │ PAPER WRITING │
                                           │ TEAM (Draft)  │
                                           └───────────────┘
```

---

## 3. Five-Phase Research Methodology

### Phase 1: DESIGN (Complete)
**Owner**: Design Team
**Duration**: Initial phase
**Deliverables**:
- ✅ Research questions defined (RQ1-RQ3)
- ✅ Hypotheses established (H1-H3)
- ✅ Experimental protocol created
- ✅ Interpretation guidelines set

**Outputs for Next Phase**:
- `01_DESIGN_TEAM_RESEARCH_FRAMEWORK.md`
- `02_EXPERIMENTAL_PROTOCOL.md`
- `03_INTEGRATED_RESEARCH_METHODOLOGY.md` (this document)

---

### Phase 2: RESEARCH (Theory & Literature)
**Owner**: Research Team
**Inputs from Phase 1**:
- Research questions and hypotheses
- Positioning relative to BuildingsBench

**Tasks**:
1. **BuildingsBench Paper Analysis**
   - Architecture details
   - Training methodology
   - Baseline performance
   - How we extend (not contradict) their work

2. **Theoretical Foundation**
   - Transfer learning literature
   - Zero-shot generalization concepts
   - Time series forecasting benchmarks
   - Data complexity in ML performance

3. **Hypothesis Refinement**
   - Find supporting citations for H1, H2, H3
   - Identify literature gaps we address
   - Establish novelty positioning

**Deliverables**:
- Literature review document
- Theoretical framework for hypotheses
- Related Work section draft (for Paper Writing Team)

**Success Criteria**:
- BuildingsBench positioning is clear and respectful
- Hypotheses have theoretical grounding
- Novelty is defensible

**Interface to Phase 3**:
Research Team provides Development Team with:
- Exact model architecture from BuildingsBench
- Training details to replicate
- Evaluation metrics to use

---

### Phase 3: DEVELOPMENT (Implementation)
**Owner**: Development Team
**Inputs from Phase 2**:
- BuildingsBench model specifications
- Evaluation protocol from Design Team

**Tasks**:
1. **Environment Setup**
   - Install dependencies
   - Set up reproducible environment
   - Document versions

2. **Model Configuration**
   - Load pre-trained Transformer
   - Freeze all parameters
   - Verify no gradient updates

3. **Data Pipeline**
   - Load US building data
   - Load Korean building data
   - Apply identical preprocessing
   - Verify consistency

4. **Experiment Execution**
   - Run Experiment A (US data)
   - Run Experiment B (Korean data)
   - Calculate MAPE and secondary metrics
   - Perform data complexity analysis

5. **Results Documentation**
   - Save predictions
   - Save evaluation metrics
   - Save complexity analysis
   - Create visualizations

**Deliverables**:
- `src/` directory with all code
- `results/` directory with outputs
- `README.md` with execution instructions
- Jupyter notebooks for exploration

**Success Criteria**:
- US MAPE approximately matches BuildingsBench baseline (~19%)
- Korean MAPE is calculated (~13%)
- Data complexity metrics computed
- Code is reproducible

**Interface to Phase 4**:
Development Team provides Validation Team with:
- Complete codebase
- Execution instructions
- Raw results files
- Complexity analysis outputs

---

### Phase 4: VALIDATION (Quality Control)
**Owner**: Validation Team
**Inputs from Phase 3**:
- Complete codebase
- Experimental results

**Tasks**:
1. **Reproducibility Check**
   - Run code from scratch
   - Verify results match reported values
   - Check for randomness issues
   - Test on different machines (if possible)

2. **Code Quality Review**
   - Check for bugs
   - Verify model is truly frozen
   - Ensure preprocessing consistency
   - Review data splits for leakage

3. **Statistical Validation**
   - Verify MAPE calculations are correct
   - Check confidence intervals
   - Validate complexity metrics
   - Ensure statistical claims are justified

4. **Interpretation Audit**
   - Flag any over-interpretation
   - Check for model-superiority claims
   - Verify data-centric framing
   - Identify limitations to acknowledge

5. **Reviewer Anticipation**
   - List potential reviewer concerns
   - Prepare responses
   - Identify weaknesses
   - Suggest additional analyses

**Deliverables**:
- Validation report with pass/fail for each criterion
- List of required fixes (if any)
- Limitations document
- Suggested responses to anticipated reviews

**Success Criteria**:
- Code reproduces results within 0.1% MAPE
- No statistical errors found
- No over-interpretation detected
- Limitations clearly documented

**Interface to Phase 5**:
Validation Team provides Paper Writing Team with:
- Approved results
- Validated claims
- Limitations to include
- Suggested hedging language

---

### Phase 5: PAPER WRITING (Manuscript)
**Owner**: Paper Writing Team
**Inputs from Phase 4**:
- Validated results
- Approved interpretations
- Limitations list

**Inputs from Phase 2**:
- Literature review
- Theoretical framework
- Related Work draft

**Tasks**:
1. **Introduction**
   - Motivation: Why cross-regional generalization matters
   - Problem: Uncertainty in Transformer generalizability
   - Contribution: Case study with data-centric analysis
   - Structure: Brief outline of paper

2. **Related Work**
   - Position BuildingsBench as foundation
   - Review transfer learning in time series
   - Discuss data complexity in forecasting
   - Identify gap: need for cross-regional studies

3. **Methodology**
   - Describe model-fixed, data-varying design
   - Detail Transformer architecture (from BuildingsBench)
   - Explain US and Korean datasets
   - Define evaluation metrics

4. **Experimental Setup**
   - Preprocessing pipeline
   - Model configuration
   - Evaluation protocol
   - Data complexity metrics

5. **Results**
   - US MAPE: ~19%
   - Korean MAPE: ~13%
   - Data complexity comparison
   - Correlation analysis (complexity ↔ MAPE)

6. **Discussion**
   - Interpret 19% vs 13% as data complexity difference
   - Discuss generalization capability
   - Address H1, H2, H3
   - Compare with BuildingsBench (extend, not compete)

7. **Limitations**
   - Single-region comparison (US vs Korea only)
   - No fine-tuning exploration
   - Specific building types
   - Temporal coverage constraints

8. **Conclusion**
   - Restate contribution
   - Emphasize data-centric insight
   - Suggest future work (multi-region, fine-tuning)

**Deliverables**:
- Complete manuscript draft
- Figures and tables
- Supplementary materials (if needed)

**Success Criteria**:
- All sections present and coherent
- No over-interpretation
- Limitations acknowledged
- Anchor statement prominently featured
- Ready for submission

---

## 4. Team Interfaces & Handoffs

### Design Team → Research Team
**Deliverables**: Research questions, hypotheses, experimental protocol
**Format**: Markdown documents
**Quality Gate**: Questions are specific and testable

### Research Team → Development Team
**Deliverables**: Model specifications, literature-backed methodology
**Format**: Technical specification document
**Quality Gate**: Development Team can implement without ambiguity

### Development Team → Validation Team
**Deliverables**: Code, results, documentation
**Format**: Git repository + results files
**Quality Gate**: Code runs successfully on first try

### Validation Team → Paper Writing Team
**Deliverables**: Validated results, approved claims, limitations
**Format**: Validation report
**Quality Gate**: No statistical errors, no over-interpretation

### Research Team → Paper Writing Team
**Deliverables**: Literature review, Related Work draft
**Format**: Markdown or LaTeX
**Quality Gate**: BuildingsBench positioning is clear

---

## 5. Cross-Team Communication Protocols

### Synchronization Points
1. **After Design**: All teams review research questions and protocol
2. **After Research**: Development Team confirms they understand model specs
3. **After Development**: Validation Team begins parallel review
4. **After Validation**: Paper Writing Team receives cleared results

### Decision-Making Authority
- **Design Team**: Final say on research questions and experimental design
- **Research Team**: Final say on literature positioning
- **Development Team**: Final say on implementation choices (within protocol)
- **Validation Team**: Final say on result approval (can block paper writing)
- **Paper Writing Team**: Final say on manuscript style and structure

### Conflict Resolution
If teams disagree:
1. Refer to anchor statement (Section 6 of `01_DESIGN_TEAM_RESEARCH_FRAMEWORK.md`)
2. Prioritize: No over-interpretation > Reproducibility > Clarity
3. Escalate to Orchestrator (in this case, the user or lead agent)

---

## 6. Quality Gates & Checkpoints

### Checkpoint 1: Design Complete
- [ ] Research questions defined
- [ ] Hypotheses testable
- [ ] Experimental protocol clear
- [ ] Interpretation guidelines set

**If any item fails**: Design Team revises before proceeding.

### Checkpoint 2: Research Complete
- [ ] BuildingsBench paper understood
- [ ] Theoretical framework solid
- [ ] Hypotheses have literature support
- [ ] Novelty is defensible

**If any item fails**: Research Team revises before Development begins.

### Checkpoint 3: Development Complete
- [ ] Code runs successfully
- [ ] US MAPE ≈ 19% (±2%)
- [ ] Korean MAPE calculated
- [ ] Complexity metrics computed
- [ ] Reproducibility documented

**If any item fails**: Development Team fixes before Validation.

### Checkpoint 4: Validation Complete
- [ ] Code reproduces results
- [ ] Statistical validity confirmed
- [ ] No over-interpretation detected
- [ ] Limitations identified

**If any item fails**: Development Team fixes OR claims are revised.

### Checkpoint 5: Paper Complete
- [ ] All sections present
- [ ] Figures/tables included
- [ ] Citations complete
- [ ] Anchor statement featured
- [ ] Limitations acknowledged

**If any item fails**: Paper Writing Team revises.

---

## 7. Risk Management Matrix

| Risk | Probability | Impact | Mitigation | Owner |
|------|-------------|--------|------------|-------|
| Model not truly frozen | Medium | High | Assert no gradients, verify weights unchanged | Development |
| Data preprocessing inconsistent | Medium | Critical | Shared pipeline, unit tests | Development |
| Over-interpretation in paper | High | Critical | Validation Team review, hedge language | Validation |
| Reproducibility failure | Medium | High | Documentation, dependencies locked | Development |
| BuildingsBench misrepresented | Low | High | Research Team literature review | Research |
| Statistical errors | Medium | High | Bootstrap CI, significance tests | Validation |
| Reviewer rejection on novelty | Medium | Medium | Clear positioning in Related Work | Research |
| Data complexity metrics weak | Low | Medium | Multiple metrics, correlation analysis | Development |

---

## 8. Success Metrics for Overall Project

### Technical Success
- ✅ US MAPE within ±2% of BuildingsBench baseline
- ✅ Korean MAPE successfully calculated
- ✅ Data complexity explains MAPE difference (correlation > 0.7)
- ✅ Code reproduces results within 0.1%

### Scientific Success
- ✅ H1 supported (model applies to Korean data)
- ✅ H2 supported (complexity explains error difference)
- ✅ H3 supported (data matters more than model)
- ✅ No over-interpretation in manuscript

### Publication Readiness
- ✅ Manuscript complete with all sections
- ✅ Figures publication-quality
- ✅ Limitations honestly acknowledged
- ✅ Reproducibility materials ready
- ✅ Positioned correctly relative to BuildingsBench

---

## 9. Timeline & Dependencies

```
Phase 1: DESIGN (Complete)
   ↓
Phase 2: RESEARCH ←─────┐
   ↓                     │ (Parallel: Literature + Development)
Phase 3: DEVELOPMENT ────┘
   ↓
Phase 4: VALIDATION
   ↓
Phase 5: PAPER WRITING
```

**Critical Path**: Design → Development → Validation → Writing
**Parallel Work**: Research Team can work concurrently with Development Team

**Estimated Phase Durations** (for planning, not deadlines):
- Design: ✅ Complete
- Research: [User decides pacing]
- Development: [User decides pacing]
- Validation: [User decides pacing]
- Writing: [User decides pacing]

---

## 10. Anchor Statement (Repeated for Emphasis)

Every team must keep this statement in mind at all times:

> **"A Transformer model pre-trained on US building data demonstrates cross-regional generalization to Korean building data, achieving lower prediction error (13% vs 19% MAPE). However, this performance difference should be interpreted as reflecting dataset complexity variation rather than model superiority, highlighting the critical role of data characteristics in determining forecasting accuracy."**

This statement should guide:
- Research Team: How to position our work
- Development Team: What results to report
- Validation Team: What interpretations to approve
- Paper Writing Team: What narrative to construct

---

## 11. Design Team Final Sign-Off

**Research Framework**: ✅ COMPLETE
**Experimental Protocol**: ✅ COMPLETE
**Methodology Integration**: ✅ COMPLETE
**Team Coordination**: ✅ DEFINED
**Quality Gates**: ✅ ESTABLISHED
**Risk Management**: ✅ PLANNED

**DESIGN PHASE STATUS**: ✅ **FULLY COMPLETE**

**Clearance for Next Phase**:
✅ **Research Team** may begin literature review and BuildingsBench analysis
✅ **Development Team** may begin environment setup (pending Research Team specs)

---

## 12. Next Actions

### Immediate (Research Team)
1. Obtain and read BuildingsBench paper
2. Document Transformer architecture details
3. Begin literature review on transfer learning
4. Draft Related Work section outline

### Upcoming (Development Team)
1. Wait for model specifications from Research Team
2. Set up development environment
3. Plan data pipeline architecture
4. Prepare reproducibility documentation structure

### Future (Validation Team)
1. Prepare validation checklist
2. Set up independent test environment
3. Plan statistical tests to conduct
4. Draft limitations template

### Future (Paper Writing Team)
1. Review anchor statement
2. Study paper structure guidelines
3. Prepare LaTeX or Markdown template
4. Plan figure layouts

---

**Document Owner**: Design Team Agent
**Master Coordination**: Orchestrator Agent
**All Teams**: Refer to this document for overall project structure
**Status**: ✅ Ready for Phase 2 (Research Team)

---

## Appendix: Quick Reference

### Key Documents
1. `01_DESIGN_TEAM_RESEARCH_FRAMEWORK.md` - Research questions, hypotheses
2. `02_EXPERIMENTAL_PROTOCOL.md` - Detailed experimental procedures
3. `03_INTEGRATED_RESEARCH_METHODOLOGY.md` - This document (overall coordination)

### Key Principles
1. **Model-Fixed, Data-Varying** - The core experimental design
2. **Data-Centric Interpretation** - Performance reflects data, not model
3. **No Over-Interpretation** - Avoid superiority claims
4. **Reproducibility First** - Everything must be reproducible

### Key Contacts (Team Roles)
- **Design Team**: Research structure and methodology
- **Research Team**: Literature and theory
- **Development Team**: Code and experiments
- **Validation Team**: Quality control
- **Paper Writing Team**: Manuscript drafting

**Project Start Date**: 2026-01-15
**Current Phase**: ✅ Design Complete → Research Team Active
**Next Milestone**: Research Team literature review complete
