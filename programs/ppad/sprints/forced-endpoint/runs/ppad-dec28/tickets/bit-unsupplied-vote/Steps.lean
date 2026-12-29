import Mathlib.Data.Nat.Find

/- Lifting steps of a shortened axis. We assume the projected walk
and the two endpoint comparisons at the change of binary prefix. -/
namespace LiftStep

variable (p : ℕ → ℕ)

def First (a b r t : ℕ) : Prop :=
  a ≤ t ∧ t < b ∧ p t = r ∧ p (t+1) = r+1 ∧
    ∀ i, a ≤ i → i ≤ t → p i ≤ r

theorem first (rise : ∀ i, p (i+1) ≤ p i+1)
    (a b r : ℕ) (ab : a ≤ b) (lo : p a ≤ r) (hi : r < p b) :
    ∃ t, First p a b r t := by
  classical
  have ex : ∃ i, a ≤ i ∧ r < p i := ⟨b,ab,hi⟩
  let j := Nat.find ex
  have h : a ≤ j ∧ r < p j := Nat.find_spec ex
  have big : j ≤ b := Nat.find_min' ex ⟨ab,hi⟩
  have hne : a ≠ j := by intro eq; rw [eq] at lo; omega
  let t := j-1
  have ht : t+1 = j := by omega
  have pre : ∀ i, a ≤ i → i ≤ t → p i ≤ r := by
    intro i ai it
    apply Nat.le_of_not_lt
    intro hr
    have : j ≤ i := Nat.find_min' ex ⟨ai,hr⟩
    omega
  have pt := pre t (by omega) (by omega)
  have up := rise t
  rw [ht] at up
  exact ⟨t, by omega, by omega, by omega, by rw [ht]; omega, pre⟩

theorem ordered {a b r s i j : ℕ} (hi : First p a b r i)
    (hj : First p a b s j) (lt : r < s) : i < j := by
  obtain ⟨_,_,_,_,ltp⟩ := hi
  obtain ⟨aj,_,pj,_,_⟩ := hj
  apply Nat.lt_of_not_ge
  intro ji
  have := ltp j aj ji
  omega

def rank (a c i : ℕ) : ℕ :=
  if i ≤ p c - p a then p a+i else p (c+1)+(i-(p c-p a+1))

def count (a c b : ℕ) : ℕ :=
  (p c-p a)+1+(p b-p (c+1))

theorem ends (a c b : ℕ) (right : p (c+1) ≤ p b) :
    rank p a c 0 = p a ∧ rank p a c (count p a c b) = p b := by
  unfold rank count
  split_ifs <;> omega

theorem lift (rise : ∀ i, p (i+1) ≤ p i+1)
    (a c b : ℕ) (ac : a ≤ c) (cb : c < b)
    (left : p a ≤ p c) (right : p (c+1) ≤ p b)
    (i : ℕ) (bound : i < count p a c b) :
    ∃ t, a ≤ t ∧ t < b ∧ p t = rank p a c i ∧ p (t+1) = rank p a c (i+1) ∧
       (First p a c (rank p a c i) t ∨ t = c ∨ First p (c+1) b (rank p a c i) t) := by
  unfold count at bound
  by_cases l : i < p c - p a
  · obtain ⟨t,h⟩ := first p rise a c (p a+i) ac (by omega) (by omega)
    have ⟨at',tc,pt,ps,_⟩ := h
    unfold rank
    rw [if_pos (by omega), if_pos (by omega)]
    exact ⟨t,at',by omega,pt,by omega,Or.inl h⟩
  by_cases e : i = p c - p a
  · refine ⟨c,ac,cb,?_,?_,Or.inr (Or.inl rfl)⟩ <;> unfold rank <;> split <;> omega
  · let r := p (c+1)+(i-(p c-p a+1))
    obtain ⟨t,h⟩ := first p rise (c+1) b r (by omega) (by omega) (by omega)
    have ⟨ct,tb,pt,ps,_⟩ := h
    refine ⟨t,by omega,tb,?_,?_,Or.inr (Or.inr ?_)⟩
    · unfold rank
      exact pt.trans (if_neg (by omega)).symm
    · unfold rank
      split <;> omega
    · unfold rank
      rw [if_neg (by omega)]
      exact h

#print axioms first
#print axioms ordered
#print axioms ends
#print axioms lift
end LiftStep
