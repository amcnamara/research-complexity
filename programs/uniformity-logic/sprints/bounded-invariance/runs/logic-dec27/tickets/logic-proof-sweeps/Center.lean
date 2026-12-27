import Std

namespace SweepCenter

-- q is the new block of the head. c is the old center.
def shift (c q : Nat) :=
  if c+1 < q then c+1 else if q+1 < c then c-1 else c

theorem radius (c i q : Nat)
    (a : i ≤ c+1) (b : c ≤ i+1) (u : i ≤ q+1) (v : q ≤ i+1) :
    shift c q ≤ q+1 ∧ q ≤ shift c q+1 := by
  unfold shift
  split <;> first | omega | (split <;> omega)

theorem physical (c i q : Nat)
    (a : i ≤ c+1) (b : c ≤ i+1) (u : i ≤ q+1) (v : q ≤ i+1) :
    (c < shift c q → i = c+1 ∧ q = c+2) ∧
    (shift c q < c → i+1 = c ∧ q+2 = c) := by
  unfold shift
  split <;> first | omega | (split <;> omega)

theorem witnessed (i c : Nat → Nat) (initial : c 0 = i 0)
    (update : ∀ t, c (t+1) = shift (c t) (i (t+1))) (t : Nat) :
    (∃ u, u ≤ t ∧ c t ≤ i u) ∧ (∃ u, u ≤ t ∧ i u ≤ c t) := by
  induction t with
  | zero => exact ⟨⟨0, by omega, by omega⟩, ⟨0, by omega, by omega⟩⟩
  | succ t ih =>
    obtain ⟨⟨u, h, l⟩, ⟨v, k, r⟩⟩ := ih
    rw [update]
    unfold shift
    split
    · exact ⟨⟨t+1, by omega, by omega⟩, ⟨v, by omega, by omega⟩⟩
    · split
      · exact ⟨⟨u, by omega, by omega⟩, ⟨t+1, by omega, by omega⟩⟩
      · exact ⟨⟨u, by omega, by omega⟩, ⟨v, by omega, by omega⟩⟩

theorem blockGap {p q r : Nat} (pos : 0 < r) (gap : p ≤ q+r) :
    p/r ≤ q/r+1 := by
  rw [← Nat.add_div_right _ pos, Nat.le_div_iff_mul_le pos]
  exact Nat.le_trans (Nat.div_mul_le_self p r) gap

theorem directed (x c : Nat → Nat) (r : Nat) (pos : 0 < r)
    (initial : c 0 = x 0 / r)
    (update : ∀ t, c (t+1) = shift (c t) (x (t+1) / r)) (t : Nat) :
    ((∀ u, u ≤ t → x u ≤ x (t+1) + r) → c t ≤ c (t+1)) ∧
    ((∀ u, u ≤ t → x (t+1) ≤ x u + r) → c (t+1) ≤ c t) := by
  obtain ⟨⟨u, h, l⟩, ⟨v, k, b⟩⟩ :=
    witnessed (fun i => x i / r) c initial update t
  rw [update]
  constructor
  · intro right
    have f := blockGap pos (right u h)
    unfold shift
    split <;> first | omega | (split <;> omega)
  · intro left
    have g := blockGap pos (left v k)
    unfold shift
    split <;> first | omega | (split <;> omega)

#print axioms radius
#print axioms physical
#print axioms witnessed
#print axioms blockGap
#print axioms directed
end SweepCenter
