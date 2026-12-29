import Mathlib.Tactic

open Module Submodule

namespace JointCorrection

variable {F V : Type} [Field F] [AddCommGroup V] [Module F V]

theorem avoidTwo {p q : Submodule F V} (hp : p ≠ ⊤) (hq : q ≠ ⊤) :
    ∃ x : V, x ∉ p ∧ x ∉ q := by
  rw [Ne, Submodule.eq_top_iff'] at hp hq
  push_neg at hp hq
  obtain ⟨x,hx⟩ := hp
  obtain ⟨y,hy⟩ := hq
  by_cases a : x ∈ q
  · by_cases b : y ∈ p
    · refine ⟨x+y, ?_, ?_⟩
      · intro e
        exact hx (by simpa using p.sub_mem e b)
      · intro e
        exact hy (by simpa using q.sub_mem e a)
    exact ⟨y,b,hy⟩
  exact ⟨x,hx,a⟩

theorem growAway {p k : Submodule F V} {x : V} (d : Disjoint p k)
    (hx : x ∉ p ⊔ k) : Disjoint p (k ⊔ span F {x}) := by
  rw [Submodule.disjoint_def]
  intro y yp yk
  obtain ⟨w,hw,t,ht,rfl⟩ := Submodule.mem_sup.mp yk
  have e : t ∈ p ⊔ k := by
    have a : w+t ∈ p ⊔ k := Submodule.mem_sup_left yp
    have b : w ∈ p ⊔ k := Submodule.mem_sup_right hw
    simpa using (p ⊔ k).sub_mem a b
  have ds : Disjoint (p ⊔ k) (span F {x}) :=
    Submodule.disjoint_span_singleton.mpr fun h => False.elim (hx h)
  have : t = 0 := Submodule.disjoint_def.mp ds t e ht
  subst t
  rw [add_zero] at yp ⊢
  exact Submodule.disjoint_def.mp d w yp hw

/-- Simultaneously complement the tail coordinate space and the desired
    invisible message space. The common complement is the graph on the
    early coordinates used in the prefix completion. -/
theorem commonComplement [FiniteDimensional F V] (p q : Submodule F V)
    (eq : finrank F p = finrank F q) :
    ∃ k, IsCompl p k ∧ IsCompl q k := by
  classical
  let ok (i : ℕ) := ∃ k : Submodule F V, Disjoint p k ∧ Disjoint q k ∧ finrank F k = i
  have z : ok 0 := ⟨⊥, disjoint_bot_right, disjoint_bot_right, by simp⟩
  obtain ⟨k,dp,dq,r⟩ := Nat.findGreatest_spec (Nat.zero_le (finrank F V)) z
  have same : finrank F (p ⊔ k : Submodule F V) = finrank F (q ⊔ k : Submodule F V) := by
    have a := Submodule.finrank_sup_add_finrank_inf_eq p k
    have b := Submodule.finrank_sup_add_finrank_inf_eq q k
    rw [disjoint_iff.mp dp,eq] at a
    rw [disjoint_iff.mp dq] at b
    exact Nat.add_right_cancel (a.trans b.symm)
  have full : p ⊔ k = ⊤ ∨ q ⊔ k = ⊤ := by
    by_contra! bad
    obtain ⟨x,hp,hq⟩ := avoidTwo bad.1 bad.2
    let l := k ⊔ span F {x}
    have hl : ok (finrank F l) := ⟨l, growAway dp hp, growAway dq hq, rfl⟩
    have lt : k < l := lt_of_le_of_ne le_sup_left (by
      intro e
      have a : l ≤ k := e.ge
      exact hp (Submodule.mem_sup_right (a (Submodule.mem_sup_right
        (Submodule.subset_span (Set.mem_singleton x))))))
    have more := Submodule.finrank_lt_finrank_of_lt lt
    rw [r] at more
    exact (not_lt_of_ge (Nat.le_findGreatest l.finrank_le hl)) more
  refine ⟨k, isCompl_iff.mpr ⟨dp, codisjoint_iff.mpr ?_⟩,
    isCompl_iff.mpr ⟨dq, codisjoint_iff.mpr ?_⟩⟩
  · rcases full with h|h
    · exact h
    · exact Submodule.eq_top_of_finrank_eq (by rw [same,h]; simp)
  · rcases full with h|h
    · exact Submodule.eq_top_of_finrank_eq (by rw [← same,h]; simp)
    · exact h

#print axioms avoidTwo
#print axioms growAway
#print axioms commonComplement
end JointCorrection
