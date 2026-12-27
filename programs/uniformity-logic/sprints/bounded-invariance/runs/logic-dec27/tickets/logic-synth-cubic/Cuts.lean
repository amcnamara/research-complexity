import Std

namespace Reuse

-- Erasing the assigned record of each selected path pays for one element.
theorem countCodes {X Y : Type} [DecidableEq Y] (enc : X → Y)
    (inj : ∀ x y, enc x = enc y → x = y)
    (xs : List X) (ys : List Y) (nd : xs.Nodup)
    (inside : ∀ x ∈ xs, enc x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have hd := List.nodup_cons.mp nd
    have hm := inside x (by simp)
    have hpos : 0 < ys.length := by cases ys <;> simp_all
    have small := ih (ys.erase (enc x)) hd.2 (by
      intro z hz
      have ne : enc z ≠ enc x := by
        intro eq
        exact hd.1 ((inj z x eq) ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (inside _ (by simp [hz])))
    rw [List.length_erase_of_mem hm] at small
    rw [List.length_cons]
    omega

-- Choose one successful emitter path for each prescribed row tuple x.
-- The number of possible immutable seeds is strictly below 2^(s+1).
theorem seedBound {X R S C : Type} (d w s B : Nat)
    (row : X → Fin d → R) (dist : ∀ x y, (∀ i, row x i = row y i) → x = y)
    (seed : X → S) (record : X → Fin d → C) (ok : X → X → Fin d → Prop)
    (splice : ∀ x y i, seed x = seed y → record x i = record y i → ok x y i)
    (guard : ∀ x y i, ok x y i → row x i = row y i)
    (xs : List X) (nd : xs.Nodup) (many : xs.length = 2^(d*w))
    (codes : List (S × (Fin d → C))) (inside : ∀ x ∈ xs, (seed x, record x) ∈ codes)
    (few : codes.length ≤ (2^(s+1)-1)*(2^B)^d) : d*w ≤ s+d*B := by
  classical
  have inj : ∀ x y, (seed x, record x) = (seed y, record y) → x = y := by
    intro x y eq
    have h := Prod.mk.inj eq
    exact dist x y fun i => guard x y i (splice x y i h.1 (congrFun h.2 i))
  have le := Nat.le_trans (countCodes (fun x => (seed x, record x)) inj xs codes nd inside) few
  rw [many, ← Nat.pow_mul, Nat.mul_comm B d] at le
  have pos : 0 < 2^(s+1) := Nat.pow_pos (by decide)
  have lt := Nat.mul_lt_mul_of_pos_right (show 2^(s+1)-1 < 2^(s+1) by omega)
    (show 0 < 2^(d*B) from Nat.pow_pos (by decide))
  rw [← Nat.pow_add] at lt
  apply Nat.le_of_not_lt
  intro h
  have rev := Nat.pow_le_pow_right (show 2 > 0 by decide)
    (show s+1+d*B ≤ d*w by omega)
  exact (Nat.not_le_of_gt (Nat.lt_of_le_of_lt le lt)) rev

-- One prescribed coordinate per step. A sweep goes from u to v.
def mix (u v : Nat → Bool) (j k : Nat) : Bool := if k < j then v k else u k

theorem sweep (u v : Nat → Bool) (w j k : Nat) (hk : k < w) :
    mix u v 0 k = u k ∧ mix u v w k = v k ∧
    (k ≠ j → mix u v j k = mix u v (j+1) k) ∧
    (mix u v j j, mix u v (j+1) j) = (u j, v j) := by
  simp [mix, hk]
  intro h
  by_cases le : k < j
  · simp [le, show k < j+1 by omega]
  · simp [le, show ¬ k < j+1 by omega]

theorem recover (rows : Nat → Nat → Bool) (w j : Nat) (hj : j < w)
    (fixed : ∀ i, i < w → i ≠ j → rows i j = rows (i+1) j) :
    (rows j j, rows (j+1) j) = (rows 0 j, rows w j) := by
  have left : ∀ i, i ≤ j → rows i j = rows 0 j := by
    intro i h
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [← fixed i (by omega) (by omega)]
      exact ih (by omega)
  have right : ∀ i, j < i → i ≤ w → rows i j = rows (j+1) j := by
    intro i hi hw
    induction i with
    | zero => omega
    | succ i ih =>
      by_cases he : i = j
      · rw [he]
      · rw [← fixed i (by omega) he]
        exact ih (by omega) (by omega)
  rw [left j (by omega), right w hj (by omega)]

#print axioms countCodes
#print axioms seedBound
#print axioms sweep
#print axioms recover
end Reuse
