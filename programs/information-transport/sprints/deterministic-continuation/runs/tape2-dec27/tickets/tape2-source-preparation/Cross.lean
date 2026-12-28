import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Deterministic parts of the two-copy argument and the estimate with
   discarded levels. The field, probability, and machine are separate. -/
namespace Preparation
open Finset

/-- Use the cyclic group for T. The two copy labels together identify a row. -/
theorem tags {T X : Type} [AddLeftCancelSemigroup T] :
    Function.Injective (fun z : T × T × X × X =>
      ((z.2.1, z.2.2.2), (z.2.1 + z.1, z.2.2.1))) := by
  rintro ⟨t, i, x, y⟩ ⟨u, j, v, w⟩ h
  simp only [Prod.mk.injEq] at h ⊢
  obtain ⟨⟨rfl, rfl⟩, ht, rfl⟩ := h
  exact ⟨add_left_cancel ht, rfl, rfl, rfl⟩

variable {E U V : Type} [DecidableEq U] [DecidableEq V]

/-- Double count by either endpoint. Weights are changed bits in a row. -/
theorem oneSide (s : Finset E) (site : E → U) (w : E → ℕ) (b : ℕ)
    (mass : ∀ u ∈ s.image site, b ≤ ∑ e ∈ s with site e = u, w e) :
    (s.image site).card * b ≤ ∑ e ∈ s, w e := by
  have h := sum_le_sum mass
  rw [sum_const, sum_fiberwise_of_maps_to
    (fun e he => mem_image_of_mem site he)] at h
  exact h

theorem bothSides (s : Finset E) (left : E → U) (right : E → V) (w : E → ℕ)
    (v b : ℕ) (used : v ≤ (s.image left).card + (s.image right).card)
    (ml : ∀ u ∈ s.image left, b ≤ ∑ e ∈ s with left e = u, w e)
    (mr : ∀ u ∈ s.image right, b ≤ ∑ e ∈ s with right e = u, w e) :
    v * b ≤ 2 * ∑ e ∈ s, w e := by
  refine (Nat.mul_le_mul_right b used).trans ?_
  rw [add_mul, two_mul]
  exact Nat.add_le_add (oneSide s left w b ml) (oneSide s right w b mr)

/-- Each row of one occupied first copy uses a different second copy.
    The sum over second copies counts each bit only once. -/
theorem distance (s : Finset E) (fst : E → U) (snd : E → V) (w : E → ℕ)
    (v b : ℕ) (joint : Function.Injective (fun e => (fst e, snd e)))
    (i : U) (rows : v ≤ 2 * (s.filter fun e => fst e = i).card)
    (column : ∀ j ∈ s.image snd, v * b ≤ 2 * ∑ e ∈ s with snd e = j, w e) :
    v^2 * b ≤ 4 * ∑ e ∈ s, w e := by
  let t := s.filter fun e => fst e = i
  have inj : Set.InjOn snd t := by
    intro x hx y hy eq
    exact joint (Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) eq)
  have incl : t.image snd ⊆ s.image snd := image_subset_image (filter_subset _ _)
  have size : v ≤ 2 * (s.image snd).card := by
    have le := card_le_card incl
    rw [card_image_of_injOn inj] at le
    exact rows.trans (Nat.mul_le_mul_left 2 le)
  have counted := sum_le_sum column
  rw [sum_const, ← mul_sum, sum_fiberwise_of_maps_to
    (fun e he => mem_image_of_mem snd he)] at counted
  calc
    v^2 * b = v * (v * b) := by ring
    _ ≤ 2 * (s.image snd).card * (v * b) := Nat.mul_le_mul_right _ size
    _ = 2 * ((s.image snd).card * (v * b)) := by ring
    _ ≤ 2 * (2 * ∑ e ∈ s, w e) := Nat.mul_le_mul_left 2 counted
    _ = 4 * ∑ e ∈ s, w e := by ring

/-- At a discarded level the increment is zero. -/
theorem increment {r f b x y : ℕ} (old : b ≤ r) (keep : Bool) :
    (if keep then max b (r + 1 + min f (x+y) - f) else r) +
        (if keep then f else 0) ≤
      r + 1 + x + y + (if keep ∧ r + 1 + min f (x+y) - f ≤ b then f else 0) := by
  cases keep <;> simp
  · omega
  · split <;> omega

/-- In (5), taking the maximum with a natural floor absorbs any
    truncation of the integer subtraction to zero. -/
theorem level {r f b x y : ℕ} (old : b ≤ r) (keep : Bool) (next : ℕ)
    (rule : next = if keep then max b (r + 1 + min f (x+y) - f) else r) :
    next + (if keep then f else 0) ≤
      r + 1 + x + y + f * (if next = b then 1 else 0) := by
  have hi := increment (f := f) (x := x) (y := y) old keep
  subst next
  cases keep <;> simp only [Bool.false_eq_true, ↓reduceIte, and_false,
    false_and, true_and] at hi ⊢
  · split <;> simp <;> omega
  · split <;> split at hi <;> simp only [mul_zero, mul_one] <;> omega

/-- Allow an arbitrary set of discarded steps. The bound at a kept
    step follows from increment, with the floor indicator enlarged
    to include all ranks equal to the floor. -/
theorem path (r x y : ℕ → ℕ) (keep : ℕ → Bool) (f b h : ℕ)
    (step : ∀ i < h, r (i+1) + (if keep i then f else 0) ≤
        r i + 1 + x i + y i + f * (if r (i+1) = b then 1 else 0)) :
    r h + (∑ i ∈ range h, if keep i then f else 0) ≤
        r 0 + h + (∑ i ∈ range h, x i) + (∑ i ∈ range h, y i) +
        f * ∑ i ∈ range h, if r (i+1) = b then 1 else 0 := by
  induction h with
  | zero => simp
  | succ h ih =>
    have a := ih (fun i hi => step i (by omega))
    have t := step h (by omega)
    simp only [sum_range_succ, mul_add]
    omega

/-- Sum the paths for (9), paying for the shared set of retained levels. -/
theorem charge (s : Finset E) (r x y : E → ℕ → ℕ) (keep : ℕ → Bool)
    (f b h q L F : ℕ) (initial : ∀ e ∈ s, r e 0 = q)
    (step : ∀ e ∈ s, ∀ i < h,
       r e (i+1) + (if keep i then f else 0) ≤
       r e i + 1 + x e i + y e i + f * (if r e (i+1) = b then 1 else 0))
    (xs : ∀ e ∈ s, (∑ i ∈ range h, x e i) ≤ L + h)
    (ys : ∀ e ∈ s, (∑ i ∈ range h, y e i) ≤ L + h)
    (floor : ∀ i < h, (∑ e ∈ s, if r e (i+1) = b then 1 else 0 : ℕ) ≤ F) :
    s.card * ((range h).filter fun i => keep i).card * f ≤
      s.card * (q + 3*h + 2*L) + f*h*F := by
  have bound : ∀ e ∈ s, (∑ i ∈ range h, if keep i then f else 0) ≤
      q + 3*h + 2*L + f * ∑ i ∈ range h, if r e (i+1) = b then 1 else 0 := by
    intro e he
    have hp := path (r e) (x e) (y e) keep f b h (step e he)
    have ix := xs e he
    have iy := ys e he
    rw [initial e he] at hp
    omega
  have raw := sum_le_sum bound
  rw [sum_add_distrib, sum_const, ← sum_filter, sum_const, sum_const,
    ← mul_sum, sum_comm (s := s) (t := range h)] at raw
  have cap := sum_le_sum (s := range h) (fun i hi => floor i (mem_range.mp hi))
  rw [sum_const, card_range] at cap
  rw [mul_assoc, mul_assoc f h F]
  exact raw.trans (Nat.add_le_add_left (Nat.mul_le_mul_left _ cap) _)

/-- The smaller arithmetic margin still gives the required contradiction. -/
theorem noCore {W q f h g L F p v : ℕ} (pos : 0 < q) (used : 0 < v)
    (gap : 6*(q+3*h+2*L) + q ≤ 6*(g*f))
    (cap : 2*(f*h) ≤ 5*q)
    (total : W*g*f ≤ W*(q+3*h+2*L) + f*h*F)
    (floor : 30*F ≤ p*v) (degree : (p+1)*v ≤ 2*W) : False := by
  have left := Nat.mul_le_mul_left W gap
  have right := Nat.mul_le_mul_right F cap
  have sparse : W ≤ 15*F := by
    apply Nat.le_of_mul_le_mul_right _ pos
    linarith
  linarith

#print axioms tags
#print axioms oneSide
#print axioms bothSides
#print axioms distance
#print axioms increment
#print axioms level
#print axioms path
#print axioms charge
#print axioms noCore
end Preparation
