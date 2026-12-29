import Swap

/-! With several cycles, a fixed full answer can fail on one of several
indistinguishable breaks, even when each pair admits a common answer. -/
namespace SingleUse
variable {I J B : Type} [DecidableEq J] [DecidableEq I]
variable (T : Tree I J B) (x : Rows I J B) (f : I → I)

theorem deadAlong {v : V I J B} (i : I) (b : B)
    (ok : ∀ j, dest x j = some (f j)) (dark : live x (x.β b) = false)
    (t : out (change x i b) v) (j : I) (hit : Reach f i j) :
    v.r (pos x j) = false := by
  have base : v.r (pos x i) = false := by
    have w := walk _ t i
    have eq : dest (change x i b) i = none := by
      simp [dest, change]
      exact dark
    rw [eq] at w
    exact w
  induction hit with
  | here => exact base
  | @step k _ ih =>
    by_cases eq : k = i
    · exact eq.symm ▸ base
    have w := walk _ t k
    have ev : dest (change x i b) k = some (f k) := by
      rw [← ok k]
      simp [dest, change, live, eq]
    rw [ev] at w
    exact w.trans ih

theorem fewer {v : V I J B} (i : I) (b : B)
    (ok : ∀ j, dest x j = some (f j)) (back : Reach f i (f i))
    (dark : live x (x.β b) = false)
    (t : out (change x i b) v) : out x v := by
  have at_f := deadAlong x f i b ok dark t _ back
  have point : v.r (x.β (x.γ i)) = false := by
    have hit := ok i
    simp only [dest] at hit
    split at hit
    next liveHere =>
      rw [live_eq x liveHere, Option.some.inj hit]
      exact at_f
    next => contradiction
  have eq : p x (s x v) = p (change x i b) (s (change x i b) v) := by
    unfold p
    congr 1
    funext z
    change (if live x z then v.r (x.β (x.γ z.1)) else false) =
      (if live x z then v.r (x.β (if z.1 = i then b else x.γ z.1)) else false)
    by_cases hz : z.1 = i
    · have bad : v.r (x.β b) = false := off _ t _ dark
      simp [hz, bad, point]
    · simp [hz]
  exact eq.trans t

def possible (j i : I) (b : B) :=
  Reach f i j ∧ Reach f i (f i) ∧ live x (x.β b) = false ∧
    (∀ k, x.γ k ≠ b) ∧ cell T x i b

/-- If each dependency cycle admits a switch then no fixed full answer
is legal for the given input and every switch in its transcript. -/
theorem missingChoice (ok : ∀ j, dest x j = some (f j))
    (cover : ∀ j, ∃ i b, possible T x f j i b)
    (v : V I J B) (ep : endpoint x v) :
    ∃ i b, (∀ k, x.γ k ≠ b) ∧ live x (x.β b) = false ∧
      trace T x = trace T (change x i b) ∧ ¬ endpoint (change x i b) v := by
  have to : out x (u x) := by
    have pt (i) : live x (x.β (x.γ i)) = true := by
      have h := ok i
      simp only [dest] at h
      split at h <;> simp_all
    simp [out, s, p, u, pt]
  apply Classical.byContradiction
  intro none
  have all (j i b) (h : possible T x f j i b) : endpoint (change x i b) v := by
    apply Classical.byContradiction
    exact fun no => none ⟨i, b, h.2.2.2.1, h.2.2.1, indistinguishable T x i b h.2.2.2.2, no⟩
  rcases ep with ⟨ne, ⟨hd, nt⟩|⟨t, nh⟩⟩
  · have pre : out x (p x v) := congrArg (p x) hd
    have eq : p x v = start := by
      apply classify x pre false
      intro j
      obtain ⟨i,b,h⟩ := cover j
      have keep {a : V I J B} (t' : out (change x i b) a) := fewer x f i b ok h.2.1 h.2.2.1 t'
      rcases (all j i b h).2 with ⟨newhd,_⟩|⟨newt,_⟩
      · have a : out (change x i b) (p (change x i b) v) :=
          congrArg (p (change x i b)) newhd
        have same : p x v = p (change x i b) v :=
          (congrArg (p x) newhd).symm.trans (keep a)
        rw [same]
        exact deadAlong x f i b ok h.2.2.1 a j h.1
      · exact False.elim (nt (keep newt))
    unfold inp at hd
    rw [eq] at hd
    have ev : u x = v := hd
    exact nt (ev ▸ to)
  · apply ne
    apply classify x t false
    intro j
    obtain ⟨i,b,h⟩ := cover j
    rcases (all j i b h).2 with ⟨newhd,_⟩|⟨newt,_⟩
    · have a : out (change x i b) (p (change x i b) v) :=
        congrArg (p (change x i b)) newhd
      have keep := fewer x f i b ok h.2.1 h.2.2.1 a
      have same : p x v = p (change x i b) v := (congrArg (p x) newhd).symm.trans keep
      apply False.elim
      apply nh
      rw [inp, same]
      exact newhd
    · exact deadAlong x f i b ok h.2.2.1 newt j h.1

#print axioms deadAlong
#print axioms fewer
#print axioms missingChoice
end SingleUse
