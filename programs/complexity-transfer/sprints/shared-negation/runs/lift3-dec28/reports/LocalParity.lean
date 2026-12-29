import Mathlib.Tactic

namespace LiftThree.LocalParity
abbrev Bit := ZMod 2

variable {V R : Type} [Fintype V] [DecidableEq V]

def within (a : V → Bit) (I : Finset V) : Prop :=
  ∀ i, i ∉ I → a i = 0

def evalRow (a x : V → Bit) : Bit := ∑ i, a i * x i

theorem one (b : Bit) (h : b ≠ 0) : b = 1 := by
  revert h b
  decide

theorem two (b : Bit) : b + b = 0 := by
  revert b
  decide

theorem correction (a x : V → Bit) (i : V) (z : Bit) :
    evalRow a (fun j => x j + if j = i then z else 0) =
      evalRow a x + a i * z := by
  simp [evalRow, mul_add, Finset.sum_add_distrib]

/-- Small combinations give an extension at a new variable. The size estimate
    is needed only for combinations supported in the enlarged domain. -/
theorem extend (a : R → V → Bit) (b : R → Bit) (cost : R → ℕ)
    (join : R → R → R)
    (weight : ∀ r s, cost (join r s) ≤ cost r + cost s)
    (coeff : ∀ r s j, a (join r s) j = a r j + a s j)
    (rhs : ∀ r s, b (join r s) = b r + b s)
    (D : ℕ) (I : Finset V) (i : V) (fresh : i ∉ I) (x : V → Bit)
    (small : ∀ r, cost r ≤ D → within (a r) (insert i I) → 2 * cost r ≤ D)
    (valid : ∀ r, cost r ≤ D → within (a r) I → evalRow (a r) x = b r) :
    ∃ y : V → Bit, (∀ j ∈ I, y j = x j) ∧
      ∀ r, cost r ≤ D → within (a r) (insert i I) → evalRow (a r) y = b r := by
  have old : ∀ r, cost r ≤ D → within (a r) (insert i I) →
      a r i = 0 → evalRow (a r) x = b r := by
    intro r hr hs h0
    apply valid r hr
    intro j hj
    by_cases e : j = i
    · rwa [e]
    · exact hs j (by simp [e, hj])
  by_cases has : ∃ p, cost p ≤ D ∧ within (a p) (insert i I) ∧ a p i ≠ 0
  · obtain ⟨p,hp,sp,np⟩ := has
    let z := b p - evalRow (a p) x
    refine ⟨fun j => x j + if j = i then z else 0, ?_, ?_⟩
    · intro j hj
      have e : j ≠ i := by rintro rfl; contradiction
      simp [e]
    · intro r hr sr
      rw [correction]
      by_cases e : a r i = 0
      · simp [e, old r hr sr e]
      have bound : cost (join r p) ≤ D := by
        have := weight r p
        have h₁ := small r hr sr
        have h₂ := small p hp sp
        omega
      have cancels : within (a (join r p)) I := by
        intro j hj
        rw [coeff]
        by_cases h : j = i
        · rw [h, one _ e, one _ np, two]
        · have out : j ∉ insert i I := by simp [h, hj]
          simp [sr j out, sp j out]
      have eq := valid _ bound cancels
      have add : evalRow (a (join r p)) x = evalRow (a r) x + evalRow (a p) x := by
        simp only [evalRow, coeff, add_mul, Finset.sum_add_distrib]
      rw [add, rhs] at eq
      rw [one _ e, one_mul]
      dsimp [z]
      have hx : evalRow (a r) x = b r + b p - evalRow (a p) x :=
        eq_sub_iff_add_eq.mpr eq
      rw [hx]
      have hh : ∀ a b c : Bit, a + b - c + (b - c) = a := by decide
      exact hh _ _ _
  · refine ⟨x, by simp, ?_⟩
    intro r hr hs
    apply old r hr hs
    by_contra hn
    exact has ⟨r,hr,hs,hn⟩

end LiftThree.LocalParity
