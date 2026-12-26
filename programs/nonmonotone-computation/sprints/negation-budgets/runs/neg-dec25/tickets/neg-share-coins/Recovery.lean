import MatchingWitnessInversions

/-!
Arithmetic of transcript averaging, then a deterministic packing bound for the
four-address counterexample using the archived named-wire DAG semantics.
Sampling, synthesis of the positive cuts and expectations are in the proof.
-/
namespace SelectorCoins

def cell (B h : Nat) := 6 * (B*h) + h
def samples (B h : Nat) := 3 * cell B h + 6 * h
def low (B h : Nat) := cell B h + 3 * h

theorem constants (B h : Nat) :
    3 * low B h = samples B h + 3*h ∧
    3 * (low B h + cell B h) + 3*h = 2 * samples B h := by
  unfold samples low
  omega

theorem rank_bound {B h a : Nat} (pos : 0 < h) (cap : a ≤ B * samples B h) :
    a / cell B h ≤ 3 * B := by
  have hc : 0 < cell B h := by unfold cell; omega
  have e : (3*B+1) * cell B h = B * samples B h + h := by
    unfold samples
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add B, Nat.mul_assoc, Nat.mul_left_comm B 3,
      Nat.mul_left_comm B 6]
    unfold cell
    omega
  have small : a < (3*B+1) * cell B h := by omega
  exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hc).2 small)

/-- The odd cut at rank j needs only a comparison of a + votes, when
    we have isolated the correct cell of a. -/
theorem decode {B h a votes j : Nat} (bit : Bool) (pos : 0 < h)
    (good : if bit then low B h + cell B h ≤ votes else votes ≤ low B h)
    (inCell : a / cell B h = j) :
    (bit = true ↔ (j+1) * cell B h + low B h ≤ a + votes) := by
  have hc : 0 < cell B h := by unfold cell; omega
  have lo := (Nat.le_div_iff_mul_le hc).mp (Nat.le_of_eq inCell.symm)
  have hi := (Nat.div_lt_iff_lt_mul hc).mp (show a / cell B h < j+1 by omega)
  rw [Nat.succ_mul] at hi ⊢
  cases bit <;> simp at good ⊢ <;> omega

/-- If a cell can contribute to a fixed total, it is the actual cell. -/
theorem fixed_total {a rest j g : Nat} (total : a + rest = g) :
    (j ≤ a ∧ g - j ≤ rest) ↔ j = a := by omega

open MatchingHalfCliqueDual MatchingWitnessInversions

/-- Data positions run from 0 to 32. Address a should read one
    precisely when position + a is 3 modulo 4. -/
def right (gs : List Gate) (w : Nat) (out : Nat → Nat)
    (x : Nat → Nat → Bool) (i : Nat) :=
  ∀ a, a < 4 → (run w (x i) gs (out a) = true ↔ (i+a)%4 = 3)

def potential (gs : List Gate) (w : Nat) (x : Nat → Nat → Bool) (i : Nat) :=
  i + 3 * (15 - signature w (x i) gs)

theorem gap {gs : List Gate} {w : Nat} {out : Nat → Nat} {x : Nat → Nat → Bool}
    {i j : Nat} (cost4 : cost gs ≤ 4) (lt : i < j) (chain : Below (x i) (x j))
    (left : right gs w out x i) (next : right gs w out x j) :
    potential gs w x i + 4 ≤ potential gs w x j := by
  have bound : signature w (x i) gs < 16 := by
    have h := bounded gs w (x i)
    exact Nat.lt_of_lt_of_le h (Nat.pow_le_pow_right (by decide) cost4)
  unfold potential
  rcases drop_or_monotone gs w _ _ chain with drop | ⟨eq, mono⟩
  · omega
  · have a : 3 - i%4 < 4 := by omega
    have yes := (left _ a).mpr (by omega)
    have b := (next _ a).mp (mono _ yes)
    omega

/-- A purported increasing enumeration of m+1 hits has m ≤ 19. -/
theorem at_most_twenty {gs : List Gate} {w : Nat} {out : Nat → Nat}
    {x : Nat → Nat → Bool} {m : Nat} (cost4 : cost gs ≤ 4)
    (chain : ∀ i j, i < j → j ≤ 32 → Below (x i) (x j))
    (hit : Nat → Nat) (step : ∀ i, i < m → hit i < hit (i+1))
    (range : ∀ i, i ≤ m → hit i ≤ 32)
    (correct : ∀ i, i ≤ m → right gs w out x (hit i)) :
    m + 1 ≤ 20 := by
  have gains : ∀ i, i ≤ m → 4*i ≤ potential gs w x (hit i) := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro le
      have lt := step i le
      have prev : i ≤ m := by omega
      have g := gap cost4 lt (chain _ _ lt (range _ le)) (correct _ prev) (correct _ le)
      have prior := ih prev
      omega
  have last := gains m (Nat.le_refl _)
  have endAt := range m (Nat.le_refl _)
  unfold potential at last
  omega

#print axioms constants
#print axioms rank_bound
#print axioms decode
#print axioms fixed_total
#print axioms gap
#print axioms at_most_twenty
end SelectorCoins
