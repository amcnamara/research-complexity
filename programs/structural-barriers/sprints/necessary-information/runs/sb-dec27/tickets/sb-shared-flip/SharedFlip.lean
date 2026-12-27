import EarlyParity

/-! Selection from a single check on one or two ladders.
No independence is assumed for the two individual hints. -/
namespace SharedFlip
open Finset
noncomputable section
open scoped Classical

theorem cancellation (a b f : Bool) :
    ((a ^^ f) ^^ (b ^^ f)) = (a ^^ b) := by
  cases a <;> cases b <;> cases f <;> rfl

variable {ι Ω : Type*}

def Hit (w : ι → Bool) (g : ι → ℝ) (h : ℝ) (i : ι) : Prop :=
  w i = true ∧ h < g i

/-- On parity agreement, all gaps exceed the whole-unit cutoff, and
some originally wrong block was not requested at the individual cutoff. -/
def Survives (s : Finset ι) (w : ι → Bool) (g : ι → ℝ) (f : Bool) (l h : ℝ) : Prop :=
  (s.filter (fun j => w j = true)).card % 2 = f.toNat ∧
  (∀ j ∈ s, l < g j) ∧ ∃ i ∈ s, Hit w g h i

/-- A second original error suffices as witness even when repaired. -/
theorem partner [DecidableEq ι] {s : Finset ι} {w : ι → Bool} {g : ι → ℝ}
    {f : Bool} {l h : ℝ} (hs : Survives s w g f l h) :
    ∃ i ∈ s, Hit w g h i ∧ (f = true ∨ ∃ j ∈ s.erase i, Hit w g l j) := by
  obtain ⟨agree, above, i, hi, hit⟩ := hs
  refine ⟨i, hi, hit, ?_⟩
  cases f with
  | true => exact Or.inl rfl
  | false =>
    right
    by_contra missing
    have eq : s.filter (fun j => w j = true) = {i} := by
      ext j
      rw [mem_filter, mem_singleton]
      constructor
      · intro hj
        by_contra ne
        exact missing ⟨j, mem_erase.mpr ⟨ne, hj.1⟩, hj.2, above j hj.1⟩
      · rintro rfl
        exact ⟨hi, hit.1⟩
    rw [eq] at agree
    simp at agree

def cost (v : ℝ) (p : Prop) := if p then v else 0

def Mass (t : Finset Ω) (μ : Ω → ℝ) (p : Ω → Prop) :=
  ∑ o ∈ t, cost (μ o) (p o)

variable {t : Finset Ω} {μ : Ω → ℝ} {P Q : Ω → Prop}

private theorem cost_nn (p : Prop) {a : ℝ} (ha : 0 ≤ a) : 0 ≤ cost a p := by
  unfold cost
  split
  · exact ha
  · exact le_rfl

private theorem nn (hn : ∀ o ∈ t, 0 ≤ μ o) (p : Ω → Prop) :
    0 ≤ Mass t μ p := sum_nonneg fun o ho => cost_nn _ (hn o ho)

private theorem two (hn : ∀ o ∈ t, 0 ≤ μ o) :
    Mass t μ (fun o => P o ∨ Q o) ≤ Mass t μ P + Mass t μ Q := by
  unfold Mass
  rw [← sum_add_distrib]
  refine sum_le_sum fun o ho => ?_
  have a := hn o ho
  by_cases hp : P o <;> by_cases hq : Q o <;> simp [hp, hq, cost, a]

private theorem cover (hn : ∀ o ∈ t, 0 ≤ μ o)
    (s : Finset ι) (U : ι → Ω → Prop)
    (hp : ∀ o, P o → ∃ i ∈ s, U i o) :
    Mass t μ P ≤ ∑ i ∈ s, Mass t μ (U i) := by
  unfold Mass
  rw [sum_comm (s := s) (t := t)]
  refine sum_le_sum fun o ho => ?_
  have a := hn o ho
  by_cases h : P o
  · obtain ⟨i,hi,hio⟩ := hp o h
    have h1 := single_le_sum (f := fun j => cost (μ o) (U j o))
      (fun j _ => cost_nn _ a) hi
    simpa only [cost, if_pos h, if_pos hio] using h1
  · simp only [cost, if_neg h]
    exact sum_nonneg fun j _ => cost_nn _ a

/-- Inequality used in (10), from pairwise product bounds on original events.
The index set covers the whole unit. Nothing asserts independence after selection. -/
theorem repairBound [DecidableEq ι] (s : Finset ι) (hn : ∀ o ∈ t, 0 ≤ μ o)
    (w : Ω → ι → Bool) (g : Ω → ι → ℝ) (f : Ω → Bool) (l h : ℝ)
    (hf : ∀ i ∈ s,
      Mass t μ (fun o => Hit (w o) (g o) h i ∧ f o = true) ≤
        Mass t μ (fun o => Hit (w o) (g o) h i) * Mass t μ (fun o => f o = true))
    (hp : ∀ i ∈ s, ∀ j ∈ s.erase i,
      Mass t μ (fun o => Hit (w o) (g o) h i ∧ Hit (w o) (g o) l j) ≤
        Mass t μ (fun o => Hit (w o) (g o) h i) *
        Mass t μ (fun o => Hit (w o) (g o) l j)) :
    Mass t μ (fun o => Survives s (w o) (g o) (f o) l h) ≤
      (∑ i ∈ s, Mass t μ (fun o => Hit (w o) (g o) h i)) *
      (Mass t μ (fun o => f o = true) +
       ∑ j ∈ s, Mass t μ (fun o => Hit (w o) (g o) l j)) := by
  let A := fun i o => Hit (w o) (g o) h i
  let B := fun i o => Hit (w o) (g o) l i
  let R := fun i o => A i o ∧ f o = true
  let T := fun i o => ∃ j ∈ s.erase i, A i o ∧ B j o
  refine le_trans (cover hn s (fun i o => R i o ∨ T i o) ?_) ?_
  · intro o ho
    obtain ⟨i,hi,b,hf'|⟨j,hj,c⟩⟩ := partner ho
    · exact ⟨i,hi,Or.inl ⟨b,hf'⟩⟩
    · exact ⟨i,hi,Or.inr ⟨j,hj,b,c⟩⟩
  · rw [sum_mul]
    refine sum_le_sum fun i hi => ?_
    rw [mul_add, mul_sum]
    refine le_trans (two hn) (add_le_add (hf i hi) ?_)
    refine le_trans (cover hn (s.erase i) (fun j o => A i o ∧ B j o) (fun _ u => u)) ?_
    refine le_trans (sum_le_sum (fun j hj => hp i hi j hj)) ?_
    exact sum_le_sum_of_subset_of_nonneg (erase_subset i s)
      (fun j _ _ => mul_nonneg (nn hn (A i)) (nn hn (B j)))

open CircularMenu EarlyParity

/-- The weaker factor used in (14), with the prior integration lemma. -/
theorem lowerFactor (s : Finset ι) (a p q : ι → ℝ)
    (e u z : ℝ) (he : 0 ≤ e) (half : 2*e ≤ 1)
    (hu : u ∈ Set.Icc (0:ℝ) 1) (hz : 0 < z) (h1 : z ≤ 1-e)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (hp : ∀ i ∈ s, p i ∈ Set.Icc (0:ℝ) 1)
    (hq : ∀ i ∈ s, q i ∈ Set.Icc (0:ℝ) 1) :
    max (risk u) e * (∑ i ∈ s, a i * min (risk (p i)) (risk (q i))) ≤
      (∑ i ∈ s, a i * mass (mix e u) (p i) (q i)) / z := by
  have pos : ∀ v ∈ Set.Icc (0:ℝ) 1, 0 ≤ risk v :=
    fun _ h => le_min h.1 (sub_nonneg.mpr h.2)
  have h : 0 < 1-e := by linarith
  have le : e ≤ e/(1-e) := (le_div_iff₀ h).mpr (by nlinarith)
  refine le_trans ?_ (afterChoice s a p q e u z he half hu hz h1 ha hp hq)
  exact mul_le_mul_of_nonneg_right
    (le_trans (max_le_max le_rfl le) (bounds e u he half hu))
    (sum_nonneg (fun i hi => mul_nonneg (ha i hi)
      (le_min (pos _ (hp i hi)) (pos _ (hq i hi)))))

end
#print axioms cancellation
#print axioms partner
#print axioms repairBound
#print axioms lowerFactor
end SharedFlip
