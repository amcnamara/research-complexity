import Mathlib.Algebra.Group.Fin.Basic
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

namespace SelectedRuns

/-- A column can test a later row starting at any earlier retained state. -/
theorem bundle {x y : ℕ → ℕ} (hy : Antitone y) {r t : ℕ} (earlier : r < t)
    (win : x t < y (t-1)) : x t < y r :=
  lt_of_lt_of_le win (hy (by omega))

/-- In the designated promise only top can exceed the saved positive.
    A negative above the saved value suffices even in the presence of holes. -/
theorem predecessor {top probe target b : ℕ} {R : Set ℕ}
    (h : target ∈ R) (rest : ∀ x ∈ R, x = top ∨ x ≤ target)
    (win : target < probe) (neg : probe ≤ b) (ht : b ≤ top) :
    target ∈ {x ∈ R | x < b} ∧
    ∀ x ∈ {y ∈ R | y < b}, x ≤ target := by
  refine ⟨⟨h, by omega⟩, ?_⟩
  rintro x ⟨hx, hb⟩
  rcases rest x hx with hxt | hxt
  · omega
  · exact hxt

/-- Winning rows have distinct targets even if the full list has ties. -/
theorem distinct {x : ℕ → ℕ} (hx : Antitone x) {r t : ℕ}
    (earlier : r < t) (fall : x t < x (t-1)) : x t < x r :=
  bundle hx earlier fall

variable {ι : Type} {M Q B : ℕ}

/-- The residue in a bin is a valid probe index. Rotate all indices at once. -/
def index (hq : 0 < Q) (cap : Q ≤ M) (z : ℕ) : Fin M :=
  ⟨z % Q, lt_of_lt_of_le (Nat.mod_lt z hq) cap⟩

/-- Each rotation assigns different probes to distinct targets in the same bin. -/
theorem separate (hq : 0 < Q) (cap : Q ≤ M) (a : Fin M) {x y : ℕ}
    (same : x / Q = y / Q) (diff : x ≠ y) :
    a + index hq cap x ≠ a + index hq cap y := by
  intro eq
  have res : x % Q = y % Q := congrArg Fin.val (add_left_cancel eq)
  have e := Nat.div_add_mod x Q
  rw [same, res, Nat.div_add_mod] at e
  exact diff e.symm

/-- Apply with f the win indicator, S the winning rows, B the bin count,
    and L an upper bound on wins retained in any bin by any one rotation. -/
theorem count [NeZero M] (hq : 0 < Q) (cap : Q ≤ M) (S : Finset ι) (x : ι → ℕ)
    (small : ∀ r ∈ S, x r < B * Q) (f : ι → Fin M → ℕ) (L : ℕ)
    (limit : ∀ (a : Fin M) b, b < B →
      ∑ r ∈ S.filter (fun r => x r / Q = b), f r (a + index hq cap (x r)) ≤ L) :
    ∑ r ∈ S, ∑ i, f r i ≤ M * (B * L) := by
  let col := fun (r : ι) (a : Fin M) => a + index hq cap (x r)
  have rot (r : ι) : ∑ a, f r (col r a) = ∑ i, f r i :=
    Fintype.sum_equiv (Equiv.addRight (index hq cap (x r))) _ _ (by intro; rfl)
  have inside : ∀ r ∈ S, x r / Q ∈ Finset.range B := fun r hr =>
    Finset.mem_range.mpr ((Nat.div_lt_iff_lt_mul hq).mpr (small r hr))
  calc
    _ = ∑ r ∈ S, ∑ a, f r (col r a) := Finset.sum_congr rfl fun r _ => (rot r).symm
    _ = ∑ a, ∑ r ∈ S, f r (col r a) := Finset.sum_comm
    _ ≤ ∑ _a : Fin M, B * L := by
      apply Finset.sum_le_sum
      intro a _
      rw [← Finset.sum_fiberwise_of_maps_to (g := fun r => x r / Q) inside]
      calc
        _ ≤ ∑ _b ∈ Finset.range B, L := Finset.sum_le_sum fun b hb =>
          limit a b (Finset.mem_range.mp hb)
        _ = B * L := by simp
    _ = M * (B * L) := by simp

/-- Bound the total span in one bin. -/
theorem span {u v : ℕ} (hq : 0 < Q) (bin : u / Q = v / Q) : u - v < Q := by
  have h := Nat.div_add_mod u Q
  rw [bin] at h
  have := Nat.div_add_mod v Q
  have := Nat.mod_lt u hq
  omega

/-- The extra zero separates distinct bins by at least H+1. -/
def encode (H x : ℕ) : ℕ := 2 * H * (x / H) + x % H

theorem hole {H x y : ℕ} (pos : 0 < H) (bins : x / H < y / H) :
    encode H x + H < encode H y := by
  have h := Nat.mul_le_mul_left (2 * H) (show x / H + 1 ≤ y / H from bins)
  rw [Nat.mul_add, Nat.mul_one] at h
  have := Nat.mod_lt x pos
  unfold encode
  omega

theorem distortion {H x y : ℕ} (pos : 0 < H) :
    encode H y - encode H x ≤ 2 * (y - x) + (H-1) := by
  have hy := Nat.div_add_mod y H
  have hx := Nat.div_add_mod x H
  have := Nat.mod_lt x pos
  unfold encode
  rw [Nat.mul_assoc, Nat.mul_assoc]
  omega

#print axioms bundle
#print axioms predecessor
#print axioms distinct
#print axioms separate
#print axioms count
#print axioms span
#print axioms hole
#print axioms distortion

end SelectedRuns
