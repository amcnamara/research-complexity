import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Use directed incidence counts for a simple undirected graph.
   There is no choice of orientation, even for tied degrees. -/
namespace GraphReview
open Finset
variable {V : Type} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj]

def hits (v : V) (B : Finset V) := (G.neighborFinset v ∩ B).card
def vol (A B : Finset V) := ∑ v ∈ A, hits G v B

theorem internal (S : Finset V) :
    vol G S S = 2 * (G.induce (↑S : Set V)).edgeFinset.card := by
  rw [← SimpleGraph.sum_degrees_eq_twice_card_edges]
  unfold vol
  rw [sum_subtype S (p := fun x => x ∈ (↑S : Set V)) (fun _ => Iff.rfl)]
  refine sum_congr rfl fun v _ => ?_
  have h := congrArg Finset.card (SimpleGraph.map_neighborFinset_induce
    (G := G) (s := (↑S : Set V)) v)
  simp [hits] at h ⊢
  convert h.symm using 2

theorem total (S : Finset V) : vol G S univ = ∑ v ∈ S, G.degree v := by
  simp [vol, hits]

private theorem row (v : V) (B : Finset V) :
    hits G v B = ∑ w ∈ B, if G.Adj v w then 1 else 0 := by
  rw [← card_filter]
  unfold hits
  congr 1
  ext
  simp [and_comm]

theorem reverse (A B : Finset V) : vol G A B = vol G B A := by
  simp only [vol, row]
  rw [sum_comm]
  refine sum_congr rfl fun w _ => sum_congr rfl fun v _ => ?_
  simp only [G.adj_comm]

private theorem splitRows (A B S : Finset V) (h : A ⊆ S) :
    vol G (S \ A) B + vol G A B = vol G S B := sum_sdiff h

theorem cut (S A : Finset V) (h : A ⊆ S) :
    vol G S S ≤ vol G A A + 2 * vol G (S \ A) S := by
  have h₁ := splitRows G A S S h
  have h₂ := splitRows G A A S h
  rw [reverse G S A] at h₂
  have h₃ : vol G (S \ A) A ≤ vol G (S \ A) S := by
    rw [reverse G _ A, reverse G _ S]
    exact sum_le_sum_of_subset h
  omega

def cap (S : Finset V) (B : ℕ) := ∑ v ∈ S, min B (G.degree v)

/-- A cap B covering all high vertices pays for all their mutual edges.
    Edges incident to low vertices are paid for at the low endpoint. -/
theorem capped (S : Finset V) (B : ℕ) (pos : 0 < B)
    (lim : vol G univ univ ≤ B * B) :
    vol G S S ≤ 2 * cap G S B := by
  let H := S.filter fun v => B < G.degree v
  have sub : H ⊆ S := filter_subset _ _
  have big : ∀ v ∈ H, B < G.degree v := fun v hv => (mem_filter.mp hv).2
  have few : H.card ≤ B := by
    apply Nat.le_of_mul_le_mul_left _ pos
    calc
      B * H.card = ∑ _v ∈ H, B := by simp [mul_comm]
      _ ≤ ∑ v ∈ H, G.degree v := sum_le_sum fun v hv => (big v hv).le
      _ ≤ ∑ v, G.degree v := sum_le_sum_of_subset (subset_univ _)
      _ ≤ B * B := by rwa [total] at lim
  have heavy : vol G H H ≤ cap G H B := by
    refine sum_le_sum fun v hv => ?_
    rw [min_eq_left (big v hv).le]
    exact (card_le_card inter_subset_right).trans few
  have light : vol G (S \ H) S ≤ cap G (S \ H) B := by
    refine sum_le_sum fun v hv => ?_
    have small : G.degree v ≤ B := le_of_not_gt fun gt =>
      (mem_sdiff.mp hv).2 (mem_filter.mpr ⟨(mem_sdiff.mp hv).1, gt⟩)
    rw [min_eq_right small]
    exact card_le_card inter_subset_left
  have sum : cap G (S \ H) B + cap G H B = cap G S B := sum_sdiff sub
  have := cut G S H sub
  omega

def level (i : ℕ) := univ.filter fun v => i < G.degree v

theorem layers (S : Finset V) (B : ℕ) :
    ∑ i ∈ range B, (S ∩ level G i).card = cap G S B := by
  simp only [level, inter_filter, inter_univ, card_filter]
  rw [sum_comm]
  refine sum_congr rfl fun v _ => ?_
  rw [← card_filter]
  have same : (range B).filter (fun i => i < G.degree v) = range (min B (G.degree v)) := by
    ext
    simp
  rw [same, card_range]

/-- At least one long degree level is rich in the witness. There is no
    monotonicity hypothesis on the edge count under a degree order. -/
theorem rich (S : Finset V) (B s : ℕ) (θ : ℝ)
    (pos : 0 < B) (lim : vol G univ univ ≤ B * B) (ht : 0 < θ)
    (mass : 0 < vol G univ univ)
    (scale : 8 * (B : ℝ) * s ≤ θ * vol G univ univ)
    (many : θ * vol G univ univ ≤ vol G S S) :
    ∃ i ∈ range B, s ≤ (level G i).card ∧
      θ * (level G i).card < 4 * ((S ∩ level G i).card : ℝ) := by
  by_contra no
  have per : ∀ i ∈ range B,
      4 * ((S ∩ level G i).card : ℝ) ≤
        4 * s + θ * (level G i).card := by
    intro i hi
    have hz := mul_nonneg ht.le (Nat.cast_nonneg (α := ℝ) (level G i).card)
    by_cases hs : s ≤ (level G i).card
    · have h := le_of_not_gt fun gt => no ⟨i, hi, hs, gt⟩
      exact h.trans (le_add_of_nonneg_left (by positivity))
    have h : ((S ∩ level G i).card : ℝ) ≤ s :=
      Nat.cast_le.mpr ((card_le_card inter_subset_right).trans (le_of_not_ge hs))
    linarith
  have h := sum_le_sum per
  have c : ∑ i ∈ range B, (level G i).card = cap G univ B := by
    simpa using layers G univ B
  rw [← mul_sum, sum_add_distrib, sum_const, card_range, nsmul_eq_mul,
    ← mul_sum, ← Nat.cast_sum, ← Nat.cast_sum, layers, c] at h
  have cl : cap G univ B ≤ vol G univ univ := by
    rw [total]
    exact sum_le_sum fun _ _ => min_le_right _ _
  have lower : (vol G S S : ℝ) ≤ 2 * (cap G S B : ℝ) := by
    exact_mod_cast capped G S B pos lim
  have m : 0 < (vol G univ univ : ℝ) := Nat.cast_pos.mpr mass
  have t := mul_le_mul_of_nonneg_left (Nat.cast_le (α := ℝ) |>.mpr cl) ht.le
  linarith [mul_pos ht m]

/-- If less than half the edges avoid A, A carries at least a quarter
    of the total degree. -/
theorem heavy (A : Finset V)
    (few : 2 * vol G (univ \ A) (univ \ A) ≤ vol G univ univ) :
    vol G univ univ ≤ 4 * vol G A univ := by
  have h := cut G univ (univ \ A) (subset_univ _)
  have eq : (univ : Finset V) \ (univ \ A) = A := by ext; simp
  rw [eq] at h
  omega

/-- Both tests use the same R. Account for each shared edge by using
    directed incidences on both sides of the inequality. -/
theorem residual (A R : Finset V) (u : ℝ) (hu : 0 < u)
    (few : 2 * vol G (univ \ A) (univ \ A) ≤ vol G univ univ)
    (test : u * vol G A univ ≤ 2 * (vol G (A ∩ R) univ : ℝ))
    (neighbors : ∀ v ∈ A ∩ R, u * G.degree v ≤ 2 * (hits G v R : ℝ)) :
    u^2 * vol G univ univ ≤ 16 * (vol G R R : ℝ) := by
  have got := sum_le_sum neighbors
  rw [← mul_sum, ← mul_sum, ← Nat.cast_sum, ← Nat.cast_sum, ← total] at got
  have keep : (∑ v ∈ A ∩ R, hits G v R) ≤ vol G R R :=
    sum_le_sum_of_subset inter_subset_right
  have pay : (vol G univ univ : ℝ) ≤ 4 * (vol G A univ : ℝ) := by
    exact_mod_cast heavy G A few
  have reach := Nat.cast_le (α := ℝ) |>.mpr keep
  linarith [mul_le_mul_of_nonneg_left pay (sq_nonneg u),
    mul_le_mul_of_nonneg_left test hu.le]

#print axioms internal
#print axioms reverse
#print axioms cut
#print axioms capped
#print axioms layers
#print axioms rich
#print axioms heavy
#print axioms residual

end GraphReview
