import Cells
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace MarginCheck

/-- Count accepted tuples directly. A discarded word has value none. -/
theorem exactPower {α : Type} [Fintype α] (mark : α → Option Bool)
    (z : Bool) (r : ℕ) :
    Fintype.card {u : Fin r → α // ∀ i, mark (u i) = some z} =
      (Fintype.card {x : α // mark x = some z}) ^ r := by
  let e : {u : Fin r → α // ∀ i, mark (u i) = some z} ≃
      (Fin r → {x : α // mark x = some z}) :=
    { toFun := fun u i => ⟨u.val i, u.property i⟩
      invFun := fun v => ⟨fun i => (v i).val, fun i => (v i).property⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  rw [Fintype.card_congr e, Fintype.card_fun, Fintype.card_fin]

/-- The two tuple events never overlap for a positive number of trials. -/
theorem exclusive {α : Type} (mark : α → Option Bool) {r : ℕ} (hr : 0 < r)
    (u : Fin r → α) (h : ∀ i, mark (u i) = some false) :
    ¬ (∀ i, mark (u i) = some true) := by
  intro bad
  have hf := h ⟨0,hr⟩
  rw [bad] at hf
  contradiction

/-- If the larger source population A is at least twice B, the power at
3t beats B^(3t) by enough for additive overhead even at population one. -/
theorem slack (A B t : ℕ) (pa : 0 < A) (gap : 2*B ≤ A) (ht : 1 ≤ t) :
    (2^t + 1) * B^(3*t) + 1 ≤ A^(3*t) := by
  have gap' := Nat.pow_le_pow_left gap (3*t)
  rw [Nat.mul_pow, Nat.mul_comm 3 t, Nat.pow_mul] at gap'
  by_cases zero : B^(3*t) = 0
  · rw [zero, Nat.mul_zero]
    exact Nat.pow_pos pa
  · have c : 2 ≤ 2^t := Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) ht
    have sq : 2 ≤ (2^t)^2 := by nlinarith
    have h : 2^t+2 ≤ (2^t)^3 := by
      nlinarith [Nat.mul_le_mul_left (2^t) sq]
    rw [Nat.mul_comm t 3] at gap'
    have h' := Nat.mul_le_mul_right (B^(3*t)) h
    nlinarith [show 1 ≤ B^(3*t) by omega]

/-- D and m are amplified counts. The correct vote receives u fixed
faces and the other receives v. Both (1,2) and (2,1) are covered. -/
theorem fixedVotes (D m C u v : ℕ) (hc : 2 ≤ C)
    (gap : (C+1)*m + 1 ≤ D) (total : u+v = 3) (bad : v ≤ 2) :
    let win := 2*C*D + u
    let lose := 2*C*m + v
    lose < win ∧ (2*C-1)*(win+lose) ≤ (2*C+3)*(win-lose) := by
  dsimp
  have times := Nat.mul_le_mul_left (2*C) gap
  have lose : 2*C*m + v < 2*C*D + u := by
    nlinarith [Nat.zero_le (C*C*m)]
  refine ⟨lose, ?_⟩
  have one : 2*C-1 + 1 = 2*C := by omega
  have two : 2*C*D + u - (2*C*m + v) + (2*C*m + v) = 2*C*D + u := by omega
  have eq : 2*C*D + u + (2*C*m + v) = 2*C*D + 2*C*m + 3 := by omega
  rw [eq]
  nlinarith [Nat.mul_le_mul_left (2*C+3) bad,
    congrArg (fun x => x*(2*C*D + 2*C*m + 3)) one,
    congrArg (fun x => (2*C+3)*x) two, Nat.zero_le (C*m)]

/-- The smaller bound is attained on a yes input with one surviving
word, even though every repetition has positive success probability. -/
theorem singleton (C : ℕ) (hc : 2 ≤ C) :
    (2*C*1 + 1) - (2*C*0 + 2) = 2*C-1 ∧
    (2*C*1 + 1) + (2*C*0 + 2) = 2*C+3 := by omega

#print axioms exactPower
#print axioms exclusive
#print axioms slack
#print axioms fixedVotes
#print axioms singleton

end MarginCheck

namespace Transfer

open CellCheck MarginCheck

private theorem prefix_range (f : ℕ → ℕ) (n : ℕ) :
    prefixSum f n = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih => rw [prefixSum, ih, Finset.sum_range_succ]

variable {α : Type} [Fintype α]

def count (mark : α → Mark) (z : Bool) : ℕ :=
  Fintype.card {x : α // mark x = some z}

/-- L is the number of tuples. The enumeration is any bijection, and
the actual slot function must implement the stated agreement predicate. -/
theorem indexedPower (mark : α → Mark) (z : Bool) (L r : ℕ)
    (e : Fin L ≃ (Fin r → α)) (a : ℕ → Mark)
    (law : ∀ (i : Fin L) (b : Bool), a i.val = some b ↔ ∀ j, mark (e i j) = some b) :
    prefixSum (fun i => hit z (a i)) L = count mark z ^ r := by
  rw [prefix_range, ← Fin.sum_univ_eq_sum_range]
  have eqv : {i : Fin L // a i.val = some z} ≃
      {u : Fin r → α // ∀ j, mark (u j) = some z} :=
    Equiv.subtypeEquiv e (fun i => law i z)
  unfold count
  rw [← exactPower, ← Fintype.card_congr eqv, Fintype.card_subtype, Finset.card_filter]
  rfl

def votes (w h L C : ℕ) (a : ℕ → Mark) (z : Bool) : ℕ :=
  prefixSum (fun y => prefixSum (fun x =>
    both z (cell w (replicated a L C) false x y)) (2*w)) h

/-- Both yes and no. From a promised source, an enumeration of tuples
and its agreement labels, count both faces in every cell of the image. -/
theorem gridMargin (mark : α → Mark) (z : Bool)
    (pos : 0 < count mark z) (gap : 2 * count mark (!z) ≤ count mark z)
    (w h L t : ℕ) (hw : 4 ≤ w) (hh : 6 ≤ h) (ht : 1 ≤ t)
    (fits : 4*(2^t*L) ≤ h) (e : Fin L ≃ (Fin (3*t) → α)) (a : ℕ → Mark)
    (law : ∀ (i : Fin L) (b : Bool), a i.val = some b ↔ ∀ j, mark (e i j) = some b) :
    let win := votes w h L (2^t) a z
    let lose := votes w h L (2^t) a (!z)
    lose < win ∧ (2*2^t-1)*(win+lose) ≤ (2*2^t+3)*(win-lose) := by
  have formula (b : Bool) :
      votes w h L (2^t) a b =
        2*2^t*count mark b^(3*t) + ((if b then 0 else 1) + 1) := by
    unfold votes
    rw [population w h L _ hw hh b false a fits, indexedPower mark b L _ e a law]
    rw [Nat.mul_assoc, Nat.add_assoc]
    rfl
  have hc : 2 ≤ 2^t := Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) ht
  simp only [formula]
  apply fixedVotes _ _ _ _ _ hc (slack _ _ _ pos gap ht)
  · cases z <;> decide
  · cases z <;> decide

#print axioms indexedPower
#print axioms gridMargin

end Transfer
