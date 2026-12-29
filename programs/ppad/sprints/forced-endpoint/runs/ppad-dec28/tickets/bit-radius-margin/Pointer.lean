import Mathlib.Data.Finset.Card
import Mathlib.Logic.Equiv.Basic

/-! Exact decision-tree obstruction for unrestricted pointer tables.
Cut the edge entering the distinguished vertex of a permutation. The
unqueried tail can be extended into either nonzero colour class. -/

namespace PointerCost

inductive Tree (α : Type) : ℕ → Type
  | leaf {k : ℕ} (out : Bool) : Tree α k
  | ask {k : ℕ} (v : α) (next : α × α → Tree α k) : Tree α (k+1)

variable {α : Type} [DecidableEq α] {k : ℕ}

def run : {d : ℕ} → Tree α d → (α → α × α) → Bool
  | _, .leaf b, _ => b
  | _, .ask v more, O => run (more (O v)) O

def Valid (s : α) (O : α → α × α) (z : α) : Prop :=
  z ≠ s ∧ (O s).2 = s ∧ (O s).1 ≠ s ∧ (O (O s).1).2 = s ∧
  ∀ x, x ≠ s → (O (O x).2).1 = x ∧ ((O (O x).1).2 = x ↔ x ≠ z)

abbrev Perm (α : Type) := Equiv.Perm α

def cut (s : α) (p : Perm α) (x : α) : α × α :=
  (if p x = s then x else p x, if x = s then s else p.symm x)

theorem cut_valid {s z : α} {p : Perm α} (hz : z ≠ s) (tip : p.symm s = z) :
    Valid s (cut s p) z := by
  have ps : p s ≠ s := by
    intro e
    exact hz (tip.symm.trans ((congrArg p.symm e.symm).trans (p.symm_apply_apply s)))
  refine ⟨hz, by simp [cut], by simp [cut, ps], by simp [cut, ps], ?_⟩
  intro x hx
  refine ⟨by simp [cut, hx], ?_⟩
  by_cases e : p x = s
  · have ez : x = z := by rw [← tip, ← e, p.symm_apply_apply]
    have hne : p.symm x ≠ x := by
      intro h
      have eq := congrArg p h
      rw [p.apply_symm_apply, e] at eq
      exact hx eq
    simp [cut, e, hx, hne, ← ez]
  · have hne : x ≠ z := by
      intro h
      apply e
      rw [h, ← tip, p.apply_symm_apply]
    simp [cut, e, hne]

def Free (s : α) (p : Perm α) (Q : Finset α) : Prop :=
  p.symm s ∉ Q ∧ ∀ x, x ∉ Q → x ≠ s → x ≠ p.symm s → p x = x

def Same (s : α) (p q : Perm α) (Q : Finset α) : Prop :=
  ∀ x ∈ Q, cut s p x = cut s q x

theorem move {s z : α} {p : Perm α} {Q : Finset α}
    (free : Free s p Q) (hz : z ≠ s) (fresh : z ∉ Q) :
    ∃ q : Perm α, q.symm s = z ∧ Same s p q Q ∧
      ∀ x, x ≠ s → x ≠ z → p x = x → q x = x := by
  by_cases e : z = p.symm s
  · exact ⟨p, e.symm, fun _ _ => rfl, fun _ _ _ eq => eq⟩
  have pz := free.2 z fresh hz e
  let q := p.trans (Equiv.swap s z)
  have iz : p.symm z = z := p.symm_apply_eq.mpr pz.symm
  refine ⟨q, by simp [q, iz], ?_, ?_⟩
  · intro x hx
    have xz : x ≠ z := fun h => fresh (h ▸ hx)
    have a : p x ≠ s := by
      intro h
      apply free.1
      rwa [← h, p.symm_apply_apply]
    have b : p x ≠ z := fun h => xz (p.injective (h.trans pz.symm))
    have fixed : q x = p x := Equiv.swap_apply_of_ne_of_ne a b
    by_cases xs : x = s
    · subst x
      simp [cut, fixed]
    · have inv : q.symm x = p.symm x := by
        simp [q, Equiv.swap_apply_of_ne_of_ne xs xz]
      simp [cut, fixed, inv]
  · intro x xs xz eq
    simp [q, eq, Equiv.swap_apply_of_ne_of_ne xs xz]

omit [DecidableEq α] in
theorem spare {C Q : Finset α} (lt : Q.card < C.card) :
    ∃ x ∈ C, x ∉ Q := by
  by_contra! h
  have ge : C.card ≤ Q.card := Finset.card_le_card (fun {_} hx => h _ hx)
  omega

/-- A transcript with a completion for either desired bit. -/
theorem transcript {s : α} {C : Bool → Finset α} (off : ∀ b, s ∉ C b)
    (T : Tree α k) {p : Perm α} {Q : Finset α} (free : Free s p Q)
    (room : ∀ b, Q.card+k < (C b).card) :
    ∃ r, ∀ b, ∃ q : Perm α, q.symm s ∈ C b ∧ Same s p q Q ∧ run T (cut s q) = r := by
  induction T generalizing p Q with
  | leaf out =>
    refine ⟨out, ?_⟩
    intro b
    obtain ⟨z, hz, fresh⟩ := spare (C := C b) (Q := Q) (by have := room b; omega)
    have ne : z ≠ s := fun e => off b (e ▸ hz)
    obtain ⟨q, h, same, _⟩ := move free ne fresh
    exact ⟨q, h.symm ▸ hz, same, rfl⟩
  | @ask k x next ih =>
    have newRoom : ∀ b, (insert x Q).card+k < (C b).card := by
      intro b
      have := Finset.card_insert_le x Q
      have := room b
      omega
    have step : ∃ q : Perm α, Same s p q Q ∧ Free s q (insert x Q) := by
      by_cases eq : x = p.symm s
      · obtain ⟨z, hz, fresh⟩ := spare (C := C false) (Q := insert x Q)
          (by have := newRoom false; omega)
        have ne : z ≠ s := fun e => off false (e ▸ hz)
        obtain ⟨q, tip, same, fixed⟩ := move free ne
          (show z ∉ Q from fun h => fresh (Finset.mem_insert_of_mem h))
        refine ⟨q, same, by rw [tip]; exact fresh, ?_⟩
        intro y hy ns nt
        simp only [Finset.mem_insert, not_or] at hy
        exact fixed y ns (tip ▸ nt) (free.2 y hy.2 ns (eq ▸ hy.1))
      · refine ⟨p, fun _ _ => rfl, ?_, ?_⟩
        · simp [Ne.symm eq, free.1]
        · intro y hy ns nt
          exact free.2 y (fun h => hy (Finset.mem_insert_of_mem h)) ns nt
    obtain ⟨q, same, good⟩ := step
    obtain ⟨r, cont⟩ := ih (cut s q x) good newRoom
    refine ⟨r, ?_⟩
    intro b
    obtain ⟨u, hu, stable, tail⟩ := cont b
    refine ⟨u, hu, ?_, ?_⟩
    · intro y hy
      exact (same y hy).trans (stable y (Finset.mem_insert_of_mem hy))
    · rw [run, ← stable x (Finset.mem_insert_self _ _)]
      exact tail

theorem lower {s : α} {C : Bool → Finset α} (off : ∀ b, s ∉ C b)
    (T : Tree α k) (room : ∀ b, k < (C b).card) :
    ∃ r, ∀ b, ∃ (O : α → α × α) (z : α), z ∈ C b ∧ Valid s O z ∧ run T O = r := by
  have free : Free s (Equiv.refl α) ∅ := by simp [Free]
  obtain ⟨r, cont⟩ := transcript off T free (by simpa using room)
  refine ⟨r, ?_⟩
  intro b
  obtain ⟨p, hp, _, hr⟩ := cont b
  have ne : p.symm s ≠ s := fun e => off b (e ▸ hp)
  exact ⟨cut s p, p.symm s, hp, cut_valid ne rfl, hr⟩

#print axioms cut_valid
#print axioms move
#print axioms spare
#print axioms transcript
#print axioms lower
end PointerCost
