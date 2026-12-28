import Small

/-! Deterministic choices once the score and concentration events hold.
The reader tests only the public right sides of listed rows. -/

namespace JointReport
variable {Z I : Type*}

/-- For each possible profile, the observer took one disagreement with g
if possible. The sign test kept the truth on all selected questions, and
g and H agree on this true tile. Here Z is restricted to its question set. -/
theorem selected (profiles : (Z → Bool) → Prop) (f g H : Z → Bool)
    (test : Z → Prop) (real : profiles f)
    (choose : ∀ p, profiles p → p ≠ g → ∃ z, test z ∧ p z ≠ g z)
    (signs : ∀ z, H z = g z) (stable : ∀ z, test z → H z = f z) :
    H = f := by
  have eq : f = g := by
    by_contra h
    obtain ⟨z, take, diff⟩ := choose f real h
    exact diff ((stable z take).symm.trans (signs z))
  exact (funext signs).trans eq.symm

variable (R : I → Z → Prop) (Q : Z → Prop) (a : I → Z → Bool)
    (vote : Z → Bool) (present : I → Prop)

def testable (i j : I) (u : Z) := R i u ∧ R j u ∧ Q u ∧ a i u ≠ a j u

def kept (tested : I → I → Z → Prop) (i : I) :=
  present i ∧ ∀ j u, tested i j u → a i u = vote u

variable {Ω : Type*} [Fintype Ω]

/-- k is a designated true survivor of joint testing. Votes need to be correct
only on its domain. Every listed hit and the no-hit choice use one decoder. -/
theorem coverage (p : Law Ω) (A : Z → Bool → Test Ω) (k : I) (z : Z)
    (tested : I → I → Z → Prop) (T : I → Prop)
    (cover : R k z) (legal : Q z) (alive : present k)
    (symm : ∀ i j u, tested i j u → tested j i u)
    (inside : ∀ i j u, tested i j u → testable R Q a i j u)
    (find : ∀ i j, present i → present j → (∃ u, testable R Q a i j u) →
      ∃ u, tested i j u)
    (correct : ∀ u, R k u → Q u → a k u = vote u)
    (fallback : Ω → ℝ) (bits : I → Ω → ℝ)
    (base : ¬ T k → 1/20 ≤ corr p (A z (a k z)) fallback)
    (reports : ∀ i, kept a vote present tested i → T i → R i z →
        7/20 ≤ corr p (A z (a i z)) (bits i))
    (choice : Option I)
    (valid : ∀ i, choice = some i → kept a vote present tested i ∧ T i ∧ R i z)
    (noneHit : choice = none → ∀ i, kept a vote present tested i → T i → ¬ R i z) :
    1/20 ≤ corr p (A z (a k z)) (choice.elim fallback bits) := by
  have stays : kept a vote present tested k := by
    refine ⟨alive, ?_⟩
    intro j u t
    obtain ⟨rk, _, q, _⟩ := inside k j u t
    exact correct u rk q
  cases choice with
  | none => exact base (fun h => noneHit rfl k stays h cover)
  | some i =>
    obtain ⟨keep, exc, hit⟩ := valid i rfl
    have eq : a k z = a i z := by
      by_contra h
      obtain ⟨u, t⟩ := find k i alive keep.1 ⟨z, cover, hit, legal, h⟩
      exact (inside k i u t).2.2.2 ((stays.2 i u t).trans (keep.2 k u (symm k i u t)).symm)
    rw [eq]
    exact le_trans (by norm_num : (1:ℝ)/20 ≤ 7/20) (reports i keep exc hit)

#print axioms selected
#print axioms coverage
end JointReport
