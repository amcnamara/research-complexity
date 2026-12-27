import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Counting on the tied executions of majority.md, using exact rational numbers.
The two area and pattern bounds are local to padded strings. Ties may meet
a transcript only partially. No product assumption on that intersection.
-/

namespace MajorityDeadline

abbrev Cell := Finset (ℕ × ℕ)
def left (Y : Cell) := (Y.image Prod.fst).card
def right (Y : Cell) := (Y.image Prod.snd).card
def width (Y : Cell) := max (left Y) (right Y)
def side (Y : Cell) : Bool := decide (left Y < right Y)
def invArea (Y : Cell) : ℚ := 1 / (Y.card : ℚ)
def slots (Y : Cell) (k : ℕ) := (2:ℚ) ^ min (width Y) k
def paid (Y : Cell) (k : ℕ) (c : Bool) : ℚ :=
  if c = side Y then slots Y k else 0

lemma area (Y : Cell) : Y.card ≤ width Y ^ 2 := by
  have h : Y ⊆ (Y.image Prod.fst) ×ˢ (Y.image Prod.snd) := by
    intro p hp
    exact Finset.mem_product.mpr ⟨Finset.mem_image_of_mem _ hp,
      Finset.mem_image_of_mem _ hp⟩
  have b := Finset.card_le_card h
  rw [Finset.card_product] at b
  rw [pow_two]
  exact b.trans (Nat.mul_le_mul (le_max_left (left Y) (right Y)) (le_max_right (left Y) (right Y)))

lemma control {Y : Cell} (hy : Y.Nonempty) : 1 ≤ (width Y:ℚ)^2 * invArea Y := by
  have hp : (0:ℚ) < Y.card := by exact_mod_cast Finset.card_pos.mpr hy
  have ha : (Y.card:ℚ) ≤ (width Y:ℚ)^2 := by exact_mod_cast area Y
  unfold invArea
  rw [← mul_div_assoc, mul_one]
  exact (le_div_iff₀ hp).mpr (by simpa using ha)

variable {I : Type} [Fintype I]

/-- A flip that switches the selector and preserves the whole cell pays
exactly once for every two copies of the same projection width. -/
theorem switch (Y : I → Cell) (c : I → Bool) (k : ℕ) (flip : I ≃ I)
    (same : ∀ i, Y (flip i) = Y i) (opposite : ∀ i, c (flip i) = !(c i)) :
    ∑ i, slots (Y i) k = 2 * ∑ i, paid (Y i) k (c i) := by
  let f := fun i => paid (Y i) k (c i)
  have pairs (i : I) : slots (Y i) k = f i + f (flip i) := by
    unfold f paid
    rw [same, opposite]
    cases c i <;> cases side (Y i) <;> simp
  simp_rw [pairs, Finset.sum_add_distrib]
  rw [Equiv.sum_comp flip f, two_mul]

/-- Collect local bounds over all padded strings, with no independence. -/
lemma collect {J : Type} [Fintype J] [DecidableEq J]
    (key : I → J) (f : I → ℚ) (cost : ℚ)
    (cap : ∀ j, ∑ i with key i = j, f i ≤ cost) :
    ∑ i, f i ≤ (Fintype.card J:ℚ) * cost := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => cap j)
  rw [Finset.sum_fiberwise, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  exact h

lemma tangent {L k : ℕ} (hk : 3*L ≤ 2*k) {Y : Cell} (hy : Y.Nonempty) :
    (L:ℚ) * (3 - (L:ℚ)^2 * invArea Y) ≤ 2 * (min (width Y) k:ℕ) := by
  have hu : (0:ℚ) ≤ invArea Y := div_nonneg zero_le_one (Nat.cast_nonneg _)
  rcases le_total (width Y) k with h|h
  · rw [min_eq_left h]
    have hpos : 0 < (width Y:ℚ) := by
      have h0 := (Finset.card_pos.mpr hy).trans_le (area Y)
      exact_mod_cast (Nat.pos_of_ne_zero (fun he => by simp [he] at h0) : 0 < width Y)
    apply le_of_mul_le_mul_left _ (sq_pos_of_pos hpos)
    have h₁ := mul_nonneg (show (0:ℚ) ≤ (L:ℚ)^3 by positivity)
      (sub_nonneg.mpr (control hy))
    have h₂ := mul_nonneg (sq_nonneg ((width Y:ℚ) - L))
      (show (0:ℚ) ≤ 2 * (width Y:ℚ) + L by positivity)
    linarith only [h₁, h₂]
  · rw [min_eq_right h]
    have hb : 3*(L:ℚ) ≤ 2*k := by exact_mod_cast hk
    linarith only [hb, show (0:ℚ) ≤ (L:ℚ)^3 * invArea Y by positivity]

lemma mean {L k : ℕ} (Y : I → Cell) (hy : ∀ i, (Y i).Nonempty)
    (hk : 3*L ≤ 2*k)
    (bound : (L:ℚ)^2 * ∑ i, invArea (Y i) ≤ Fintype.card I) :
    (Fintype.card I:ℚ) * L ≤ ∑ i, ((min (width (Y i)) k:ℕ):ℚ) := by
  have lower := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => tangent hk (hy i))
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, ← Finset.mul_sum, ← Finset.mul_sum] at lower
  linarith only [lower, mul_le_mul_of_nonneg_left bound (Nat.cast_nonneg L)]

lemma pow_aux (j : ℕ) : (j:ℚ) + 1 ≤ 2 ^ j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, Nat.cast_succ]
    linarith [show (0:ℚ) ≤ j by positivity]

/-- A discrete support line for base two avoids a real convexity dependency. -/
lemma support (L a : ℕ) :
    (2:ℚ)^L * ((a:ℚ) + 2 - L) ≤ 2 * 2^a := by
  by_cases h : L ≤ a
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [pow_add, Nat.cast_add, ← mul_assoc, mul_comm 2 ((2:ℚ)^L), mul_assoc]
    exact mul_le_mul_of_nonneg_left (by linarith [pow_aux j, show (0:ℚ) ≤ j by positivity])
      (by positivity)
  by_cases eq : L = a + 1
  · rw [eq, pow_succ, Nat.cast_add, Nat.cast_one]
    exact le_of_eq (by ring)
  have drop : (a:ℚ) + 2 ≤ L := by exact_mod_cast (show a + 2 ≤ L by omega)
  exact le_trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) (sub_nonpos.mpr drop))
    (by positivity)

lemma aggregate {L k : ℕ} (Y : I → Cell)
    (h : (Fintype.card I:ℚ) * L ≤ ∑ i, ((min (width (Y i)) k:ℕ):ℚ)) :
    (Fintype.card I:ℚ) * (2:ℚ)^L ≤ ∑ i, slots (Y i) k := by
  have line := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => support L (min (width (Y i)) k))
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    Finset.sum_const, Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul, nsmul_eq_mul, ← Finset.mul_sum] at line
  unfold slots
  linarith only [line, mul_le_mul_of_nonneg_left h (show (0:ℚ) ≤ 2^L by positivity)]

/-- I consists of tied executions only. V counts all middle-layer tables.
R indexes pairs of a table and a padded reader word, W pairs of a reader
input and a padded observer word. The communication and probe argument
supplies these finite sets, the flip and the two local bounds. -/
theorem majority_cost {R W : Type} [Fintype R] [Fintype W]
    [DecidableEq R] [DecidableEq W] (k q V : ℕ) (pos : 0 < V)
    (count : Fintype.card I = (k+1)*(2*k+1)*V)
    (nr : Fintype.card R = (2*k+2)*V)
    (nw : Fintype.card W = (2*k+1)^2 * 2^q)
    (Y : I → Cell) (nonempty : ∀ i, (Y i).Nonempty)
    (c : I → Bool) (flip : I ≃ I) (same : ∀ i, Y (flip i) = Y i)
    (opposite : ∀ i, c (flip i) = !(c i))
    (reader : I → R) (observer : I → W)
    (partition : ∀ r, ∑ i with reader i = r, invArea (Y i) ≤ 1)
    (patterns : ∀ w, ∑ i with observer i = w, paid (Y i) k (c i) ≤ V) :
    2*k+1 < 2*(q+2)^2 := by
  by_contra! bad
  have low : (q+2)^2 ≤ k := by omega
  have high : 3*(q+2) ≤ 2*k := by nlinarith
  have b := collect reader (fun i => invArea (Y i)) 1 partition
  rw [nr, mul_one] at b
  have mass : ((q+2:ℕ):ℚ)^2 * ∑ i, invArea (Y i) ≤ Fintype.card I := by
    rw [count]
    apply le_trans (mul_le_mul_of_nonneg_left b (sq_nonneg _))
    norm_cast
    exact (Nat.mul_le_mul_right _ low).trans (by nlinarith [Nat.zero_le (k*V)])
  have lower := aggregate Y (mean Y nonempty high mass)
  rw [switch Y c k flip same opposite] at lower
  have upper := collect observer (fun i => paid (Y i) k (c i)) V patterns
  rw [nw] at upper
  have gap : 2 * (((2*k+1:ℕ)^2 * 2^q:ℕ):ℚ) * V <
      (Fintype.card I:ℚ) * (2:ℚ)^(q+2) := by
    rw [count]
    push_cast
    rw [pow_add]
    have vp : (0:ℚ) < V := by exact_mod_cast pos
    have hp : (0:ℚ) < 2 * (2*(k:ℚ)+1) * V * 2^q := by positivity
    linarith only [hp]
  linarith only [gap, lower, upper]

#print axioms switch
#print axioms majority_cost

end MajorityDeadline
