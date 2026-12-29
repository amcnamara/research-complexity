import Clock

/-! Use check.sh to compile the earlier ticket's pinned Clock.lean first.
    The two tag values can use different evaluations with the same schedule. -/

namespace Tagged
open PrefixClock

variable {I : Type} (stage : I → ℕ) (val : I → Bool)
  (eval : (I → Bool) → I → Bool)

def ready (t : Clock) (i : I) :=
  decide (stage i = 0) || t (stage i - 1)

def step (a : I → Bool) (t : Clock) (i : I) :=
  ready stage t i && eval a i

theorem enabled (k : ℕ) (i : I) :
    ready stage (prefixBits k) i = decide (stage i < k+1) := by
  apply Bool.eq_iff_iff.mpr
  simp [ready, prefixBits]
  omega

/-- The constant gates and all ordered gates are correct whenever all strictly
    earlier stages have their correct values. Inputs can include the fixed tag. -/
def ordered : Prop := ∀ (a : I → Bool) i,
  (∀ j, stage j < stage i → a j = val j) → eval a i = val i

theorem path {L : ℕ} (hL : 0 < L) (order : ordered stage val eval) (x y : Vertex I) :
    S L (step stage eval) x = y ∧ P L stage y = x ↔
      ∃ k < L, x = state stage val k ∧ y = state stage val (k+1) := by
  apply mutualEdges hL
  · intro k _
    funext i
    unfold step
    rw [enabled]
    by_cases hi : stage i < k+1
    · have h : eval (visible stage val k) i = val i := by
        apply order
        intro j hj
        simp [visible, prefixBits, show stage j < k by omega]
      simp [h, hi, visible, prefixBits]
    · simp [hi, visible, prefixBits]
  · intro k _ i hi a ha
    unfold step
    rw [enabled, order a i ha]
    simp [show stage i < k+1 by omega]

variable [DecidableEq I] (c : I)

def clear (a : I → Bool) (i : I) := if i = c then false else a i

def extraS (L : ℕ) (x : Vertex I) : Vertex I :=
  (prefixBits L, step stage eval x.2 x.1)

def extraP (y : Vertex I) : Vertex I :=
  (y.1, clear c y.2)

theorem extra {L : ℕ} (order : ordered stage val eval)
    (top : ∀ i, stage i ≤ stage c) (limit : stage c < L) (x y : Vertex I) :
    extraS stage eval L x = y ∧ extraP c y = x ↔
      x = (prefixBits L, clear c val) ∧ y = (prefixBits L, val) := by
  have gate (a : I → Bool) (i : I) (h : ∀ j, stage j < stage i → a j = val j) :
      step stage eval a (prefixBits L) i = val i := by
    unfold step
    rw [enabled, order a i h]
    have := top i
    simp [show stage i < L+1 by omega]
  constructor
  · rintro ⟨rfl, h⟩
    have clock : x.1 = prefixBits L := congrArg Prod.fst h.symm
    have data (i : I) : x.2 i = clear c (step stage eval x.2 (prefixBits L)) i := by
      have e := congrFun (congrArg Prod.snd h.symm) i
      change x.2 i = clear c (step stage eval x.2 x.1) i at e
      rw [clock] at e
      exact e
    have trace (d : ℕ) : ∀ i, stage i = d →
        step stage eval x.2 (prefixBits L) i = val i := by
      induction d using Nat.strong_induction_on with
      | h d ih =>
        intro i hi
        apply gate
        intro j hj
        have ne : j ≠ c := by
          intro eq
          exact (not_lt_of_ge (top i)) (eq ▸ hj)
        rw [data j, clear, if_neg ne]
        exact ih (stage j) (by omega) j rfl
    have headEq : extraS stage eval L x = (prefixBits L, val) := by
      refine Prod.ext rfl ?_
      change step stage eval x.2 x.1 = val
      rw [clock]
      exact funext fun i => trace _ i rfl
    rw [headEq] at h
    exact ⟨h.symm, headEq⟩
  · rintro ⟨rfl, rfl⟩
    refine ⟨Prod.ext rfl ?_, rfl⟩
    funext i
    apply gate
    intro j hj
    have ne : j ≠ c := by
      intro eq
      exact (not_lt_of_ge (top i)) (eq ▸ hj)
    exact if_neg ne

#print axioms path
#print axioms extra

end Tagged
