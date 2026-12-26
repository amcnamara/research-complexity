import Progress

namespace HostOverlap
variable {α : Type} (C : Cube α)

def Below (lo : α → Prop) (x : α) : Prop := ∃ a, lo a ∧ Within C x a

/- Upper and lower envelope hypotheses on the auxiliary positive score. -/
structure Envelope (lo hi : α → Prop) (f s : α → Nat) : Prop where
  lower : ∀ x, 2 * rank C hi x + f x ≤ s x
  upper : ∀ x, s x ≤ 2 * (2 * C.band x + 1) + f x
  low : ∀ x, Below C lo x → s x ≤ 2 * (2 * C.band x) + f x
  mono : ∀ x y, C.le x y → s x ≤ s y

/- There is a single completion witnessing any one auxiliary reversal.
   Only the upward set from z in its band might need to be added. -/
theorem mixed {lo hi : α → Prop} (ok : Valid C lo hi)
    (f s : α → Nat) (env : Envelope C lo hi f s) (x z : α)
    (rev : s x ≤ s z) (tie : s x = s z → C.wt x ≤ C.wt z) :
    ∃ hi', (∀ a, hi a → hi' a) ∧ Valid C lo hi' ∧
      2 * rank C hi' x + f x ≤ 2 * rank C hi' z + f z := by
  by_cases e : z = x
  · subst z
    exact ⟨hi, fun _ h => h, ok, Nat.le_refl _⟩
  have outside : ¬C.le z x := by
    intro zx
    have w := C.lighter zx e
    have := tie (Nat.le_antisymm rev (env.mono _ _ zx))
    omega
  by_cases h : Below C lo z
  · refine ⟨hi, fun _ a => a, ok, ?_⟩
    have := env.low z h
    have := env.lower x
    have := bounds C hi z
    omega
  have keep : Valid C lo (put hi z) := by
    rintro a b (ha | rfl) hb ab
    · exact ok a b ha hb ab
    · exact h ⟨b, hb, ab⟩
  have same : Above C (put hi z) x ↔ Above C hi x := by
    constructor
    · rintro ⟨a, ha | rfl, ax⟩
      · exact ⟨a, ha, ax⟩
      · exact (outside ax.1).elim
    · rintro ⟨a, ha, ax⟩
      exact ⟨a, Or.inl ha, ax⟩
  have eq : rank C (put hi z) x = rank C hi x := by
    unfold rank
    split <;> split <;> first | rfl | exact False.elim (by solve_by_elim [same.mp, same.mpr])
  refine ⟨put hi z, fun _ a => Or.inl a, keep, ?_⟩
  rw [eq, (fixed C keep).2 z (Or.inr rfl)]
  exact Nat.le_trans (env.lower x) (Nat.le_trans rev (env.upper z))

/- A failed universal rank query can be fixed by exposing one tuple. -/
theorem universal {β ι : Type} (possible : (α → Nat) → Prop)
    (points : β → ι → α) (test : β → (ι → Nat) → Prop) :
    (∀ r, possible r → ∀ b, test b (fun i => r (points b i))) ∨
    (∃ r, possible r ∧ ∃ b, ∀ r' : α → Nat, (∀ i, r' (points b i) = r (points b i)) →
      ¬ test b (fun i => r' (points b i))) := by
  classical
  apply Classical.or_iff_not_imp_left.mpr
  intro fail
  apply Classical.byContradiction
  intro no
  apply fail
  intro r pr b
  apply Classical.byContradiction
  intro neg
  apply no
  refine ⟨r, pr, b, ?_⟩
  intro r' eq
  have h : (fun i => r' (points b i)) = (fun i => r (points b i)) := funext eq
  rw [h]
  exact neg

/- The commitment to satisfy *all* requests for one rank is equivalent
   to the existence of every positive cut for its joint score. -/
def separates (g A B : α → Prop) : Prop :=
  (∀ x, A x → g x) ∧ (∀ z, B z → ¬g z)

private theorem least (p : Nat → Prop) (n : Nat) (h : p n) :
    ∃ m, p m ∧ ∀ k, p k → m ≤ k := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases small : ∃ k, k < n ∧ p k
    · obtain ⟨k, lt, pk⟩ := small
      exact ih k lt pk
    · exact ⟨n, h, fun k pk => Nat.le_of_not_gt (fun lt => small ⟨k, lt, pk⟩)⟩

theorem all_requests (cheap : (α → Prop) → Prop) (s : α → Nat)
    (zero : cheap (fun _ => False)) :
    (∀ A B, (¬∃ g, cheap g ∧ separates g A B) →
      ∃ x z, A x ∧ B z ∧ s x ≤ s z) ↔
    (∀ n, cheap (fun x => n ≤ s x)) := by
  constructor
  · intro answer n
    let A := fun x => n ≤ s x
    let B := fun x => s x < n
    have sep : ∃ g, cheap g ∧ separates g A B := by
      apply Classical.byContradiction
      intro none
      obtain ⟨x, z, ax, bz, rev⟩ := answer A B none
      unfold A at ax
      unfold B at bz
      omega
    obtain ⟨g, cg, pos, neg⟩ := sep
    have eq : g = A := by
      funext x
      exact propext ⟨fun gx => Nat.le_of_not_gt (fun h => neg x h gx), pos x⟩
    rw [eq] at cg
    exact cg
  · intro cut A B hard
    apply Classical.byContradiction
    intro no
    apply hard
    by_cases ne : ∃ x, A x
    · have ex : ∃ n, ∃ x, A x ∧ s x = n := by
        obtain ⟨x, ax⟩ := ne
        exact ⟨s x, x, ax, rfl⟩
      obtain ⟨n, hn⟩ := ex
      obtain ⟨m, ⟨x, ax, eq⟩, le⟩ := least (fun n => ∃ x, A x ∧ s x = n) n hn
      refine ⟨_, cut m, ?_, ?_⟩
      · intro y ay
        exact le _ ⟨y, ay, rfl⟩
      · intro z bz h
        exact no ⟨x, z, ax, bz, by rw [eq]; exact h⟩
    · exact ⟨_, zero, fun x ax => (ne ⟨x, ax⟩).elim, fun _ _ h => h⟩

#print axioms mixed
#print axioms universal
#print axioms all_requests
end HostOverlap
