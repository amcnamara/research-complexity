import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- A matched comparison (x,y) requires x to beat y. On the random live set A
   internal comparisons are free, outgoing comparisons pass, incoming ones
   fail, and disjoint exterior comparisons pass independently with chance 1/2. -/
noncomputable section
namespace TournamentCheck
open Finset
variable {V : Type} [DecidableEq V]
abbrev Edges (V : Type) := List (V × V)

def fresh (S : Finset V) (q : Edges V) : Prop :=
  ∀ e ∈ q, e.1 ∉ S ∧ e.2 ∉ S

def apart : Edges V → Prop
  | [] => True
  | e :: q => e.1 ≠ e.2 ∧ fresh {e.1,e.2} q ∧ apart q

def hits (A : Finset V) : Edges V → ℕ
  | [] => 0
  | e :: q => ((if e.1 ∈ A then 1 else 0) + (if e.2 ∈ A then 1 else 0)) + hits A q

def factor (r : ℝ) (A : Finset V) (e : V × V) : ℝ :=
  if e.1 ∈ A then (if e.2 ∈ A then r^2 else r)
  else (if e.2 ∈ A then 0 else 1/2)

def cost (r : ℝ) (A : Finset V) : Edges V → ℝ
  | [] => 1
  | e :: q => factor r A e * cost r A q

theorem nonneg (A : Finset V) (q : Edges V) {r : ℝ} (hr : 0 ≤ r) :
    0 ≤ cost r A q := by
  induction q with
  | nil => exact zero_le_one
  | cons e q ih =>
    rw [cost]
    apply mul_nonneg _ ih
    unfold factor
    split <;> split <;> positivity

theorem tilt (A : Finset V) (q : Edges V) (r : ℝ) :
    cost r A q = r^(hits A q) * cost 1 A q := by
  induction q with
  | nil => simp [cost, hits]
  | cons e q ih =>
    rw [cost, cost, hits, pow_add, ih]
    by_cases x : e.1 ∈ A <;> by_cases y : e.2 ∈ A <;>
      simp [factor, x, y] <;> ring

def bill (r : ℝ) (A S : Finset V) (q : Edges V) (w : ℝ) : ℝ :=
  if S ⊆ A then w * cost r A q else 0

/-- The outside factor and two possible placements of the winner suffice.
    No independence of membership indicators is assumed. -/
theorem peel {r w : ℝ} (hr : 0 ≤ r) (hw : 0 ≤ w) (A S : Finset V) (q : Edges V)
    (x y : V) :
    bill r A S ((x,y)::q) w ≤
      (1/2)*bill r A S q w + r*bill r A (insert x S) q w +
        r^2*bill r A (insert y (insert x S)) q w := by
  have b := mul_nonneg hw (nonneg A q hr)
  have c := mul_nonneg hr b
  by_cases s : S ⊆ A
  · by_cases u : x ∈ A <;> by_cases v : y ∈ A <;>
      simp [bill, cost, factor, insert_subset_iff, s, u, v] <;> nlinarith
  · simp [bill, insert_subset_iff, s]

variable {I : Type} [Fintype I] (A : I → Finset V) (μ : I → ℝ)
    (prob : ∀ i, 0 ≤ μ i) {r p : ℝ} (hp : 0 ≤ p) (hr : 0 ≤ r)
    (budget : 1/2 + r*p + (r*p)^2 ≤ 1)
    (sampling : ∀ S : Finset V, (∑ i, if S ⊆ A i then μ i else 0) ≤ p^S.card)

include prob hp hr budget sampling in
theorem weighted (q : Edges V) (good : apart q) (S : Finset V) (free : fresh S q) :
    (∑ i, bill r (A i) S q (μ i)) ≤ p^S.card := by
  induction q generalizing S with
  | nil => simpa [bill, cost] using sampling S
  | cons e q ih =>
    obtain ⟨x,y⟩ := e
    obtain ⟨ne, new, rest⟩ := good
    obtain ⟨xs,ys⟩ := free (x,y) (List.mem_cons_self ..)
    have f : fresh S q := fun z hz => free z (List.mem_cons_of_mem _ hz)
    have fxy : fresh (insert y (insert x S)) q := by
      intro z hz
      have a := f z hz
      have b := new z hz
      simp only [mem_insert, mem_singleton] at b ⊢
      exact ⟨fun h => h.elim (fun t => b.1 (.inr t))
        (fun t => t.elim (fun t => b.1 (.inl t)) a.1),
        fun h => h.elim (fun t => b.2 (.inr t))
          (fun t => t.elim (fun t => b.2 (.inl t)) a.2)⟩
    have fx : fresh (insert x S) q := fun z hz =>
      ⟨fun h => (fxy z hz).1 (mem_insert_of_mem h),
       fun h => (fxy z hz).2 (mem_insert_of_mem h)⟩
    have cy : y ∉ insert x S := by
      change x ≠ y at ne
      simp [ne.symm, show y ∉ S from ys]
    calc
      _ ≤ ∑ i, ((1/2)*bill r (A i) S q (μ i) + r*bill r (A i) (insert x S) q (μ i) +
          r^2*bill r (A i) (insert y (insert x S)) q (μ i)) :=
        sum_le_sum fun i _ => peel hr (prob i) _ _ _ _ _
      _ ≤ 1/2*p^S.card + r*p^(insert x S).card + r^2*p^(insert y (insert x S)).card := by
        rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum]
        exact add_le_add (add_le_add
          (mul_le_mul_of_nonneg_left (ih rest _ f) (by positivity))
          (mul_le_mul_of_nonneg_left (ih rest _ fx) hr))
          (mul_le_mul_of_nonneg_left (ih rest _ fxy) (sq_nonneg _))
      _ = (1/2 + r*p + (r*p)^2)*p^S.card := by
        rw [card_insert_of_not_mem cy, card_insert_of_not_mem (show x ∉ S from xs),
          pow_succ, pow_succ]
        ring
      _ ≤ _ := mul_le_of_le_one_left (by positivity) budget

def eligible (A : Finset V) (q : Edges V) (k : ℕ) : ℝ :=
  if k ≤ hits A q then cost 1 A q else 0

/- If each block's conditional union covers its exterior orders, the
    number of original columns is at least r^k. The individual summands
    may overcount orders and ignore clashes with other prescribed literals. -/
include prob hp hr budget sampling in
theorem support {C : Type} [Fintype C] (q : C → Edges V)
    (good : ∀ c, apart (q c)) (k : ℕ) (unit : ∑ i, μ i = 1) (large : 1 ≤ r)
    (cover : ∀ i, 1 ≤ ∑ c, eligible (A i) (q c) k) :
    r^k ≤ (Fintype.card C : ℝ) := by
  have localBound (i : I) (c : C) :
      r^k * eligible (A i) (q c) k ≤ cost r (A i) (q c) := by
    unfold eligible
    split
    · rename_i h
      rw [tilt (A i) (q c) r]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ large h)
        (nonneg (A i) (q c) zero_le_one)
    · rw [mul_zero]
      exact nonneg _ _ hr
  calc
    _ = ∑ i, μ i * r^k := by rw [← sum_mul, unit, one_mul]
    _ ≤ ∑ i, ∑ c, μ i * cost r (A i) (q c) := by
      apply sum_le_sum
      intro i _
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (prob i)
      calc
        _ ≤ r^k * ∑ c, eligible (A i) (q c) k :=
          le_mul_of_one_le_right (by positivity) (cover i)
        _ ≤ _ := by rw [mul_sum]; exact sum_le_sum fun c _ => localBound i c
    _ ≤ ∑ _c : C, (1:ℝ) := by
      rw [sum_comm]
      apply sum_le_sum
      intro c _
      have h := weighted A μ prob hp hr budget sampling (q c) (good c) ∅
        (by simp [fresh])
      simpa [bill] using h
    _ = _ := by simp

/- A signed block law is evaluated on the restricted identity, never sampled.
   Distinct original terms are indexed by C even when they later coincide. -/
variable {C U X : Type} [Fintype C] [Fintype U] [Fintype X]

theorem signed {w : X → ℝ} {coeff : C → ℝ} {f : C → X → ℝ}
    (unit : ∑ x, w x = 1) (exactness : ∀ x, ∑ c, coeff c * f c x = 1) :
    ∃ c, ∑ x, w x * f c x ≠ 0 := by
  have key : ∑ c, coeff c * (∑ x, w x * f c x) = 1 := by
    calc
      _ = ∑ x, w x * (∑ c, coeff c * f c x) := by
        simp only [mul_sum]
        rw [sum_comm]
        apply sum_congr rfl
        intro x _
        apply sum_congr rfl
        intro c _
        ring
      _ = _ := by simp [exactness, unit]
  by_contra no
  have every (c : C) : ∑ x, w x * f c x = 0 :=
    Classical.byContradiction fun h => no ⟨c, h⟩
  simp [every] at key

/-- Only the exterior order has nonnegative probabilities here. On the
    interior it is enough to have a single signed law that kills the
    specified failures. The magnitude of a nonzero coefficient is immaterial. -/
theorem conditional (A : Finset V) (q : C → Edges V) (k : ℕ)
    (coeff : C → ℝ) (f : U → C → X → ℝ) (ν : X → ℝ) (θ : U → ℝ)
    (hν : ∑ x, ν x = 1) (hθ : ∑ u, θ u = 1) (θpos : ∀ u, 0 ≤ θ u)
    (identity : ∀ u x, ∑ c, coeff c * f u c x = 1)
    (passes : U → C → Bool)
    (cancel : ∀ u c, (∑ x, ν x * f u c x) ≠ 0 →
      k ≤ hits A (q c) ∧ passes u c = true)
    (exterior : ∀ c, (∑ u, if passes u c then θ u else 0) ≤ cost 1 A (q c)) :
    1 ≤ ∑ c, eligible A (q c) k := by
  let b (u : U) (c : C) := if k ≤ hits A (q c) then
    (if passes u c then θ u else 0) else 0
  have live (u : U) : θ u ≤ ∑ c, b u c := by
    obtain ⟨c, hc⟩ := signed hν (identity u)
    have ⟨big, pass⟩ := cancel u c hc
    have pos (i : C) (_h : i ∈ univ) : 0 ≤ b u i := by
      unfold b
      split
      · split
        · exact θpos u
        · exact le_rfl
      · exact le_rfl
    have le := single_le_sum pos (mem_univ c)
    simpa [b, big, pass] using le
  calc
    _ = ∑ u, θ u := hθ.symm
    _ ≤ ∑ u, ∑ c, b u c := sum_le_sum fun u _ => live u
    _ ≤ _ := by
      rw [sum_comm]
      refine sum_le_sum fun c _ => ?_
      by_cases h : k ≤ hits A (q c)
      · simpa [b, eligible, h] using exterior c
      · simp [b, eligible, h]

theorem exponent {L s d k : ℝ} (big : 256 ≤ L) (slo : 16 ≤ s)
    (dhi : d ≤ L/2-s) (klo : L/2-5*s ≤ k) (pos : 0 ≤ k) :
    L^2/4 - 5*L*s/2 ≤ k * (L-d-3) := by
  calc
    _ = (L/2-5*s)*(L/2) := by ring
    _ ≤ k * (L/2) := mul_le_mul_of_nonneg_right klo (by linarith)
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) pos

#print axioms signed
#print axioms conditional
#print axioms exponent

#print axioms peel
#print axioms tilt
#print axioms weighted
#print axioms support
end TournamentCheck
