import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max

/- Independent packing check for the simultaneous small-grid construction. -/
open Finset
namespace Placement

variable {C Q : Type} [Fintype C] [DecidableEq C] {m : ℕ}

/-- Exchange a cell's color with a spare. Summing over all colorings gives
the exact number of collisions with a different cell. -/
theorem collision (a b : C) (ab : a ≠ b) (m : ℕ) :
    m * (∑ x : C → Fin m, if x a = x b then 1 else 0) = Fintype.card (C → Fin m) := by
  let swap (p : (C → Fin m) × Fin m) := (Function.update p.1 b p.2, p.1 b)
  have inv : Function.Involutive swap := by
    rintro ⟨x, i⟩
    simp [swap, Function.update_idem]
  have h := Fintype.sum_equiv (inv.toPerm swap)
    (fun p => if p.1 a = p.1 b then (1 : ℕ) else 0)
    (fun p => if p.1 a = p.2 then (1 : ℕ) else 0)
    (by
      rintro ⟨x, i⟩
      change _ = if Function.update x b i a = x b then 1 else 0
      rw [Function.update_of_ne ab])
  rw [Fintype.sum_prod_type, Fintype.sum_prod_type] at h
  rw [mul_sum]
  apply Eq.trans _ (h.trans _)
  · exact sum_congr rfl fun x _ => by
      exact (by simp : m * (if x a = x b then (1 : ℕ) else 0) =
        ∑ _i : Fin m, if x a = x b then 1 else 0)
  · simp only [sum_ite_eq, mem_univ, if_true]
    simp

variable (sq : Finset Q) (home : Q → C) (ban : Q → Finset C)

/-- Count one conflict per square and forbidden cell of the same color. -/
def conflicts (x : C → Fin m) :=
  ∑ q ∈ sq, ∑ b ∈ ban q, if x (home q) = x b then 1 else 0

theorem goodColoring (free : ∀ q ∈ sq, home q ∉ ban q)
    (d : ℕ) (bound : ∀ q ∈ sq, (ban q).card ≤ d) (m : ℕ) [NeZero m] :
    ∃ x : C → Fin m, m * conflicts sq home ban x ≤ d * sq.card := by
  obtain ⟨x, _, low⟩ := univ.exists_min_image (conflicts (m := m) sq home ban) univ_nonempty
  refine ⟨x, Nat.le_of_mul_le_mul_left ?_ (Fintype.card_pos (α := C → Fin m))⟩
  calc
    _ = ∑ _y : C → Fin m, m * conflicts sq home ban x := by simp
    _ ≤ ∑ y : C → Fin m, m * conflicts sq home ban y :=
      sum_le_sum fun y hy => Nat.mul_le_mul_left _ (low y hy)
    _ = ∑ q ∈ sq, ∑ _b ∈ ban q, Fintype.card (C → Fin m) := by
      unfold conflicts
      rw [← mul_sum, sum_comm, mul_sum]
      refine sum_congr rfl fun q hq => ?_
      rw [sum_comm, mul_sum]
      refine sum_congr rfl fun b hb => collision _ _ ?_ _
      exact fun eq => free q hq (eq.symm ▸ hb)
    _ ≤ ∑ _q ∈ sq, d * Fintype.card (C → Fin m) := by
      refine sum_le_sum fun q hq => ?_
      simpa using Nat.mul_le_mul_right (Fintype.card (C → Fin m)) (bound q hq)
    _ = _ := by simp [Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm]

/-- Choose a single color of home cells. A square survives only when none
of its forbidden cells has that color. Repeated homes and asymmetric
forbidden sets are allowed. -/
theorem packing (free : ∀ q ∈ sq, home q ∉ ban q)
    (d : ℕ) (bound : ∀ q ∈ sq, (ban q).card ≤ d) (m : ℕ) [NeZero m] :
    ∃ S ⊆ sq, (m - d) * sq.card ≤ m * (m * S.card) ∧
      ∀ q ∈ S, ∀ r ∈ S, home r ∉ ban q := by
  classical
  obtain ⟨x, cost⟩ := goodColoring sq home ban free d bound m
  let keep (i : Fin m) (q : Q) := x (home q) = i ∧ ∀ b ∈ ban q, x b ≠ i
  let retained (i : Fin m) := sq.filter (keep i)
  obtain ⟨i, _, maxSize⟩ := univ.exists_max_image (fun j => (retained j).card) univ_nonempty
  refine ⟨retained i, filter_subset _ _, ?_, ?_⟩
  · have total : sq.card ≤ (∑ j, (retained j).card) + conflicts sq home ban x := by
      simp only [retained, card_filter, conflicts]
      rw [sum_comm, ← sum_add_distrib]
      have eq : sq.card = ∑ _q ∈ sq, (1 : ℕ) := by simp
      rw [eq]
      refine sum_le_sum fun q _ => ?_
      by_cases bad : ∃ b ∈ ban q, x (home q) = x b
      · obtain ⟨b, hb, he⟩ := bad
        apply le_add_left
        have h := single_le_sum (f := fun c => if x (home q) = x c then 1 else 0)
          (fun _ _ => Nat.zero_le _) hb
        simpa only [he, if_true] using h
      · apply le_add_right
        have ok : keep (x (home q)) q :=
          ⟨rfl, fun c hc h => bad ⟨c, hc, h.symm⟩⟩
        have h := single_le_sum (f := fun j => if keep j q then 1 else 0)
          (fun _ _ => Nat.zero_le _) (mem_univ (x (home q)))
        simpa only [ok, if_true] using h
    have biggest : (∑ j, (retained j).card) ≤ m * (retained i).card := by
      simpa using sum_le_card_nsmul univ (fun j => (retained j).card) _ maxSize
    have t := Nat.mul_le_mul_left m (total.trans (Nat.add_le_add_right biggest _))
    rw [Nat.mul_add] at t
    rw [Nat.sub_mul]
    omega
  · intro q hq r hr b
    exact (mem_filter.mp hq).2.2 _ b (mem_filter.mp hr).2.1

/-- A visit to a selected level determines its square, level and point of
origin. The forbidden cells must cover every image under a nontrivial
relative level map, and the candidate squares themselves must be disjoint. -/
theorem levels {L P : Type} (square : Q → Set P) (cell : P → C)
    (move : L → P → P) (undo : L → P → P)
    (inverse : ∀ l p, undo l (move l p) = p)
    (inside : ∀ q ∈ sq, ∀ p ∈ square q, cell p = home q)
    (unique : ∀ q ∈ sq, ∀ r ∈ sq, ∀ p ∈ square q, p ∈ square r → q = r)
    (cover : ∀ q ∈ sq, ∀ p ∈ square q, ∀ i j, i ≠ j →
      cell (undo j (move i p)) ∈ ban q)
    (free : ∀ q ∈ sq, home q ∉ ban q)
    (d : ℕ) (bound : ∀ q ∈ sq, (ban q).card ≤ d) (m : ℕ) [NeZero m] :
    ∃ S ⊆ sq, (m - d) * sq.card ≤ m * (m * S.card) ∧
      ∀ q ∈ S, ∀ r ∈ S, ∀ p ∈ square q, ∀ y ∈ square r,
        ∀ i j, move i p = move j y → i = j ∧ p = y ∧ q = r := by
  obtain ⟨S, sub, size, safe⟩ := packing sq home ban free d bound m
  refine ⟨S, sub, size, ?_⟩
  intro q hq r hr p hp y hy i j equal
  have ij : i = j := by
    by_contra ne
    have hit := cover q (sub hq) p hp i j ne
    rw [equal, inverse, inside r (sub hr) y hy] at hit
    exact safe q hq r hr hit
  subst i
  have py : p = y := by simpa only [inverse] using congrArg (undo j) equal
  subst y
  exact ⟨rfl, rfl, unique q (sub hq) r (sub hr) p hp hy⟩

#print axioms collision
#print axioms goodColoring
#print axioms packing
#print axioms levels
end Placement
