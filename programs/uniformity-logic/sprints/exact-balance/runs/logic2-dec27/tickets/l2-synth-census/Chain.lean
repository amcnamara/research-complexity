import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace CensusChain
open Finset

def edits (x y : Finset ℕ) := (x \ y).card + (y \ x).card

/- A path lists the sets in order of first change, filling in skipped
   weights one element at a time. Positions outside [0,W] are unused. -/
def Path (W : ℕ) (p : ℕ → Finset ℕ) : Prop :=
  (∀ i ≤ W, (p i).card = i) ∧ (∀ i j, i ≤ j → j ≤ W → p i ⊆ p j)

theorem radius {W E i j : ℕ} {p : ℕ → Finset ℕ}
    (valid : Path W p) (hi : i ≤ W) (hj : j ≤ W)
    (left : i ≤ j+E) (right : j ≤ i+E) :
    edits (p i) (p j) ≤ E := by
  have a := valid.1 i hi
  have b := valid.1 j hj
  unfold edits
  rcases le_total i j with h | h
  · have sub := valid.2 i j h hj
    have := card_sdiff_add_card_eq_card sub
    rw [sdiff_eq_empty_iff_subset.mpr sub, card_empty]
    omega
  · have sub := valid.2 j i h hi
    have := card_sdiff_add_card_eq_card sub
    rw [sdiff_eq_empty_iff_subset.mpr sub, card_empty]
    omega

def middle (W E j : ℕ) := min W (j*(2*E+1)+E)

theorem bin {W E i : ℕ} {p : ℕ → Finset ℕ} (valid : Path W p)
    (hi : i ≤ W) : edits (p i) (p (middle W E (i/(2*E+1)))) ≤ E := by
  have lo := Nat.div_mul_le_self i (2*E+1)
  have hi' := Nat.mod_lt i (show 0 < 2*E+1 by omega)
  have eq := Nat.mod_add_div i (2*E+1)
  rw [Nat.mul_comm (2*E+1)] at eq
  apply radius valid hi
  all_goals unfold middle; omega

/- For each remaining hidden index the table is a point on a common
   completed path. A later path may depend on the entire edited reply. -/
def feasible (W E : ℕ) : ℕ → Finset ℕ → Prop
  | 0, S => S.card ≤ 1
  | q+1, S =>
    ∃ (p : ℕ → Finset ℕ) (w : ℕ → ℕ), Path W p ∧ (∀ i ∈ S, w i ≤ W) ∧
      ∀ y : Finset ℕ, feasible W E q (S.filter fun i => edits (p (w i)) y ≤ E)

theorem adaptive {W E q : ℕ} {S : Finset ℕ} (solves : feasible W E q S) :
    S.card ≤ (W/(2*E+1)+1)^q := by
  induction q generalizing S with
  | zero => simpa [feasible] using solves
  | succ q ih =>
    rw [feasible] at solves
    obtain ⟨p,w,path,upper,step⟩ := solves
    let b := W/(2*E+1)+1
    let U := fun j => S.filter fun i => edits (p (w i)) (p (middle W E j)) ≤ E
    have cover : S ⊆ (range b).biUnion U := by
      intro i hi
      have ub := upper i hi
      have idx : w i / (2*E+1) ∈ range b :=
        mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right ub))
      exact mem_biUnion.mpr ⟨_, idx, mem_filter.mpr ⟨hi, bin path ub⟩⟩
    calc
      _ ≤ ((range b).biUnion U).card := card_le_card cover
      _ ≤ ∑ j ∈ range b, (U j).card := card_biUnion_le
      _ ≤ ∑ _ ∈ range b, b^q := sum_le_sum (fun j _ => ih (step (p (middle W E j))))
      _ = b^(q+1) := by simp [sum_const, pow_succ, mul_comm]

/- A separate sum over all coordinate flips bounds parallel collections. -/
theorem parallelCount (K m W E : ℕ) (total : ℕ → ℕ)
    (endBound : total K ≤ m*W)
    (separate : ∀ i < K, total i + (2*E+1) ≤ total (i+1)) :
    K*(2*E+1) ≤ m*W := by
  have each (i : ℕ) (le : i ≤ K) : i*(2*E+1) ≤ total i := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [Nat.succ_mul]
      exact (Nat.add_le_add_right (ih (by omega)) _).trans (separate i le)
  exact (each _ le_rfl).trans endBound

/- Assign each adjacent pair to a table paying its full distance.
   Each table has a separate integer capacity. -/
theorem packed (m W E K : ℕ) (assigned : ℕ → ℕ)
    (total : K = ∑ j ∈ range m, assigned j)
    (budget : ∀ j ∈ range m, assigned j * (2*E+1) ≤ W) :
    K ≤ m * (W/(2*E+1)) := by
  rw [total]
  calc
    _ ≤ ∑ _ ∈ range m, W / (2*E+1) :=
      sum_le_sum (fun j hj => (Nat.le_div_iff_mul_le (by omega)).mpr (budget j hj))
    _ = _ := by simp

#print axioms packed
#print axioms radius
#print axioms bin
#print axioms adaptive
#print axioms parallelCount
end CensusChain
