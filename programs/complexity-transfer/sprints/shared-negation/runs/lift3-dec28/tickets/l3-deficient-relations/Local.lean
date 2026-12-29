namespace LocalRelations

/-- Support growth forces a representation with at most m rows whenever
    the description uses at most twice the budget and reduces to a small scope. -/
theorem collapse (t m supp width shift : Nat)
    (boundary : t ≤ 2*m → 3*t ≤ 5*supp)
    (sum : t ≤ 2*m) (small : supp ≤ width+shift)
    (room : 5*(width+shift) ≤ 3*m) : t ≤ m := by
  have := boundary sum
  omega

/-- Two different prescribed values of a new bit cancel to a false old equation. -/
theorem one_more {E : Type} (q : E → Bool → Bool)
    (old : ∀ e, q e false = q e true → q e false = true)
    (closed : ∀ e f, ∃ g, ∀ b, q g b = (q e b == q f b)) :
    ∃ b, ∀ e, q e b = true := by
  classical
  by_cases hf : ∀ e, q e false = true
  · exact ⟨false, hf⟩
  · obtain ⟨e, he⟩ := Classical.not_forall.mp hf
    have eft : q e false = false := Bool.eq_false_iff.mpr he
    have ett : q e true = true := by
      cases hx : q e true with
      | false => exact (he (old e (eft.trans hx.symm))).elim
      | true => rfl
    refine ⟨true, fun f => ?_⟩
    cases hx : q f true with
    | true => rfl
    | false =>
      have ff : q f false = true := by
        cases hy : q f false with
        | true => rfl
        | false =>
          have := old f (hy.trans hx.symm)
          simp [hy] at this
      obtain ⟨g, hg⟩ := closed e f
      have eq : q g false = q g true := by simp [hg, eft, ett, ff, hx]
      have := old g eq
      simp [hg, eft, ff] at this

/-- Expansion and the separation argument cannot both hold for a nonempty row set. -/
theorem separated (t privateCount : Nat) (ne : 0 < t)
    (boundary : 3*t ≤ 5*privateCount) (pairs : 2*privateCount ≤ t) : False := by
  omega

#print axioms collapse
#print axioms one_more
#print axioms separated
end LocalRelations
