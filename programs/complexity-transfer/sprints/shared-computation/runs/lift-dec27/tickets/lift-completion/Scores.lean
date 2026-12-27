import Mathlib.Data.Sym.Card
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Algebra.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Reciprocal interpolation from a separate list in each column. -/
namespace LiftCompletion.Scores

noncomputable section
open Submodule

variable {X I J : Type}

theorem times {a : I → X → ℝ} {b : J → X → ℝ}
    {V : Submodule ℝ (X → ℝ)} (gen : ∀ i j, a i * b j ∈ V)
    {f g : X → ℝ} (hf : f ∈ span ℝ (Set.range a)) (hg : g ∈ span ℝ (Set.range b)) :
    f * g ∈ V := by
  refine span_induction₂ (p := fun x y _ _ => x * y ∈ V) ?_ ?_ ?_ ?_ ?_ ?_ ?_ hf hg
  · rintro _ _ ⟨i, rfl⟩ ⟨j,rfl⟩
    exact gen i j
  · intros; rw [zero_mul]; exact V.zero_mem
  · intros; rw [mul_zero]; exact V.zero_mem
  · intro x y z _ _ _ h k
    rw [add_mul]
    exact V.add_mem h k
  · intro x y z _ _ _ h k
    rw [mul_add]
    exact V.add_mem h k
  · intro r x y _ _ h
    rw [smul_mul_assoc]
    exact V.smul_mem r h
  · intro r x y _ _ h
    rw [mul_smul_comm]
    exact V.smul_mem r h

variable (u : I → X → ℝ)
def aug : Option I → X → ℝ
  | none => 1
  | some i => u i

def mono {n : ℕ} (s : Sym (Option I) n) : X → ℝ :=
  ((s : Multiset (Option I)).map (aug u)).prod

def space (n : ℕ) := span ℝ (Set.range (mono u (n := n)))

theorem raiseDegree {n : ℕ} {f g : X → ℝ}
    (hf : f ∈ span ℝ (Set.range (aug u))) (hg : g ∈ space u n) :
    f * g ∈ space u (n+1) := by
  refine times ?_ hf hg
  intro i s
  refine subset_span (Set.mem_range.mpr ⟨Sym.cons i s, ?_⟩)
  simp only [mono, Sym.coe_cons, Multiset.map_cons, Multiset.prod_cons]

theorem oneAug : (1 : X → ℝ) ∈ span ℝ (Set.range (aug u)) :=
  subset_span (Set.mem_range.mpr ⟨none,rfl⟩)

theorem unit (n : ℕ) : (1 : X → ℝ) ∈ space u n := by
  induction n with
  | zero =>
    refine subset_span (Set.mem_range.mpr ⟨⟨0,rfl⟩, ?_⟩)
    simp [mono]
  | succ n ih => simpa using raiseDegree u (oneAug u) ih

/-- Interpolate the inverse at a nonempty list of nonzero values. -/
theorem interp {f : X → ℝ} (hf : f ∈ span ℝ (Set.range u))
    (l : List ℝ) (c : ℝ) (hc : c ≠ 0) (hl : ∀ z ∈ l, z ≠ 0) :
    ∃ g ∈ space u l.length, ∀ x, f x ∈ c :: l → f x * g x = 1 := by
  induction l generalizing c with
  | nil =>
    refine ⟨c⁻¹ • (1 : X → ℝ), (space u 0).smul_mem _ (unit u 0), ?_⟩
    intro x hx
    have e : f x = c := by simpa using hx
    simp [Pi.smul_apply, smul_eq_mul, e, hc]
  | cons b l ih =>
    obtain ⟨g,hg,h⟩ := ih b (hl b (by simp)) (fun z hz => hl z (List.mem_cons_of_mem _ hz))
    let a := c • (1 : X → ℝ) - f
    have hf' : f ∈ span ℝ (Set.range (aug u)) :=
      span_mono (by rintro _ ⟨i,rfl⟩; exact ⟨some i, rfl⟩) hf
    have ha : a ∈ span ℝ (Set.range (aug u)) :=
      sub_mem (smul_mem _ _ (oneAug u)) hf'
    refine ⟨c⁻¹ • (1 + a * g), smul_mem _ _ (add_mem (unit u _) (raiseDegree u ha hg)), ?_⟩
    intro x hx
    simp only [a, Pi.smul_apply, smul_eq_mul, Pi.add_apply, Pi.sub_apply,
      Pi.mul_apply, Pi.one_apply, mul_one]
    rcases List.mem_cons.mp hx with e|e
    · simp [e, hc]
    · have eq := h x e
      calc
        _ = c⁻¹ * (f x + (c - f x) * (f x * g x)) := by ring
        _ = 1 := by rw [eq]; simp [hc]

variable {Y : Type}

/-- Column rank certificate for a normalized score with a common dictionary
for the totals, allowing a different list of heights in every column. -/
theorem normalized [Fintype I] [Fintype J] (a : J → X → ℝ)
    (W M : Y → X → ℝ) (n : ℕ)
    (hw : ∀ y, W y ∈ span ℝ (Set.range a))
    (hm : ∀ y, M y ∈ span ℝ (Set.range u))
    (levels : ∀ y, ∃ c : ℝ, ∃ l : List ℝ, l.length = n ∧ c ≠ 0 ∧
      (∀ z ∈ l, z ≠ 0) ∧ ∀ x, M y x ∈ c :: l) :
    ∃ V : Submodule ℝ (X → ℝ),
      Module.finrank ℝ V ≤ Fintype.card J * (Fintype.card I + n).choose n ∧
      ∀ y, (fun x => W y x / M y x) ∈ V := by
  classical
  let B := fun p : J × Sym (Option I) n => a p.1 * mono u p.2
  let V := span ℝ (Set.range B)
  refine ⟨V, ?_, ?_⟩
  · have h : Module.finrank ℝ V ≤ Fintype.card (J × Sym (Option I) n) :=
      finrank_range_le_card B
    rw [Fintype.card_prod, Sym.card_sym_eq_choose, Fintype.card_option] at h
    rwa [show Fintype.card I + 1 + n - 1 = Fintype.card I + n by omega] at h
  · intro y
    obtain ⟨c,l,hl,hc,hz,hx⟩ := levels y
    obtain ⟨g,hg,he⟩ := interp u (hm y) l c hc hz
    rw [hl] at hg
    have e : (fun x => W y x / M y x) = W y * g := by
      funext x
      have t := he x (hx x)
      have z : M y x ≠ 0 := left_ne_zero_of_mul_eq_one t
      rw [Pi.mul_apply, div_eq_iff z]
      calc
        _ = W y x * 1 := (mul_one _).symm
        _ = _ := by rw [← t]; ring
    rw [e]
    exact times (fun j s => subset_span (Set.mem_range.mpr ⟨(j,s),rfl⟩)) (hw y) hg

#print axioms normalized

end
end LiftCompletion.Scores
