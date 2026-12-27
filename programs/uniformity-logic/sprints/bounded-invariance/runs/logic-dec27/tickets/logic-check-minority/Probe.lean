import Std

namespace MinorityProbe

/-- For positive p this is ceil(log₂(p+1)). -/
def bits (p : Nat) := p.log2 + 1
def horizon (d p : Nat) := 2^(d + 2*bits p) - 1

theorem roundUp (p : Nat) (pos : 0 < p) :
    p < 2^bits p ∧ 2^bits p ≤ 2*p := by
  refine ⟨Nat.lt_log2_self, ?_⟩
  have := Nat.log2_self_le (n := p) (by omega)
  rw [bits, Nat.pow_succ]
  omega

theorem writing (d p : Nat) (pos : 0 < p) :
    horizon d p + 1 ≤ 2^(d+2) * p^2 := by
  have step := (roundUp p pos).2
  have sq : (2^bits p)^2 ≤ (2*p)^2 := by
    rw [Nat.pow_two, Nat.pow_two]
    exact Nat.mul_le_mul step step
  have full := Nat.two_pow_pos (d+2*bits p)
  unfold horizon
  rw [Nat.sub_add_cancel full, Nat.pow_add, Nat.mul_comm 2 (bits p), Nat.pow_mul,
      Nat.pow_add, Nat.mul_assoc, ← Nat.mul_pow]
  exact Nat.mul_le_mul_left _ sq

/-- W j represents existence of a disagreement at exactly j. -/
def through (W : Nat → Prop) (J : Nat) := ∃ j, 0 < j ∧ j ≤ J ∧ W j

/-- The rounded query can be positive from a witness beyond J. -/
def visits (W query : Nat → Prop) (J i : Nat) :=
  query J ∧ 0 < i ∧ i ≤ J ∧ ¬through W (i-1)

theorem filtered (W query : Nat → Prop)
    (covers : ∀ J, through W J → query J) (J : Nat) :
    (∃ i, visits W query J i ∧ W i) ↔ through W J := by
  constructor
  · rintro ⟨i, ⟨_,pos,hi,_⟩,yes⟩
    exact ⟨i,pos,hi,yes⟩
  · intro yes
    have ask := covers J yes
    suffices h : ∃ i, 0 < i ∧ i ≤ J ∧ ¬through W (i-1) ∧ W i by
      obtain ⟨i,pos,hi,first,win⟩ := h
      exact ⟨i,⟨ask,pos,hi,first⟩,win⟩
    clear ask
    induction J with
    | zero =>
      obtain ⟨i,pos,hi,_⟩ := yes
      omega
    | succ J ih =>
      by_cases prev : through W J
      · obtain ⟨i,pos,hi,first,win⟩ := ih prev
        exact ⟨i,pos,by omega,first,win⟩
      obtain ⟨i,pos,hi,win⟩ := yes
      have eq : i = J+1 := by
        by_cases small : i ≤ J
        · exact False.elim (prev ⟨i,pos,small,win⟩)
        omega
      exact ⟨i,pos,hi,by simpa [eq] using prev,win⟩

/-- A bound for a fixed W and query. No algorithm to extract the
    witness size from a description of W is assumed. -/
theorem bounded (W query : Nat → Prop)
    (sound : ∀ J, query J → ∃ j, 0 < j ∧ W j) :
    ∃ C, ∀ J i, visits W query J i → i ≤ C := by
  by_cases someWin : ∃ j, 0 < j ∧ W j
  · obtain ⟨j,pos,win⟩ := someWin
    refine ⟨j, ?_⟩
    rintro J i ⟨_,_,_,none⟩
    apply Nat.le_of_not_gt
    intro large
    exact none ⟨j,pos,by omega,win⟩
  · exact ⟨0, fun J _ h => False.elim (someWin (sound J h.1))⟩

#print axioms roundUp
#print axioms writing
#print axioms filtered
#print axioms bounded
end MinorityProbe
