import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Sum

/-! Clause patterns force distinct sinks even in an overlapping binary cover DAG.
Internal nodes J and sinks T are physical vertices, not histories. -/

namespace Forced

variable {A I M C J T : Type}

/-- An abstract DAG with arbitrary child covers, decreasing rank, and no
orphan vertices. Only the sinks need to be rectangles in this argument. -/
structure Cover (A B J T : Type) where
  root : J ⊕ T
  child : J → Bool → J ⊕ T
  rank : J ⊕ T → Nat
  down : ∀ j k, rank (child j k) < rank (.inl j)
  incoming : ∀ v, v = root ∨ ∃ j k, child j k = v
  mem : J ⊕ T → A → B → Prop
  allPairs : ∀ a b, mem root a b
  step : ∀ j a b, mem (.inl j) a b → ∃ k, mem (child j k) a b
  cross : ∀ t a b a' b', mem (.inr t) a b → mem (.inr t) a' b' → mem (.inr t) a' b

variable {B : Type}

theorem Cover.hit (D : Cover A B J T) (a : A) (b : B) :
    ∃ t, D.mem (.inr t) a b := by
  suffices ∀ v, D.mem v a b → ∃ t, D.mem (.inr t) a b from this _ (D.allPairs a b)
  intro v
  induction v using (measure D.rank).wf.induction with
  | h v ih =>
    intro hv
    cases v with
    | inr t => exact ⟨t, hv⟩
    | inl j =>
      obtain ⟨k, hk⟩ := D.step j a b hv
      exact ih _ (D.down j k) hk

theorem Cover.edges [Fintype J] [Fintype T] (D : Cover A B J T) :
    Fintype.card (J ⊕ T) ≤ 2 * Fintype.card J + 1 := by
  let f : Option (J × Bool) → J ⊕ T
    | none => D.root
    | some (j,k) => D.child j k
  have h : Function.Surjective f := by
    intro v
    rcases D.incoming v with h | ⟨j,k,h⟩
    · exact ⟨none,h.symm⟩
    · exact ⟨some (j,k),h⟩
  simpa [Fintype.card_prod, Nat.mul_comm] using Fintype.card_le_of_surjective f h

/-- A clause is violated when all its selected bits match the falsifying word. -/
def bad (vars : C → I → Prop) (word : C → I → Bool) (c : C) (z : I → Bool) :=
  ∀ i, vars c i → z i = word c i

/-- Choose one representative row per attained projection. It suffices to have
any family of distinct patterns per clause. A private word has a unique legal
answer. Bob has all tables. -/
theorem bound [Fintype J] [Fintype T] [Fintype C] (P : C → Type) [∀ c, Fintype (P c)]
    (addr : A → I → M) (vars : C → I → Prop) (word : C → I → Bool)
    (row : ∀ c, P c → A)
    (sep : ∀ c p q, (∀ i, vars c i → addr (row c p) i = addr (row c q) i) → p = q)
    (priv : C → I → Bool) (unique : ∀ c d, bad vars word d (priv c) ↔ d = c)
    (D : Cover A (I → M → Bool) J T) (label : T → C)
    (valid : ∀ t a b, D.mem (.inr t) a b →
      bad vars word (label t) (fun i => b i (addr a i))) :
    let S := ∑ c, Fintype.card (P c)
    S ≤ Fintype.card T ∧ 2 * S ≤ Fintype.card (J ⊕ T) + 1 := by
  classical
  let table (c : C) (p : P c) (i : I) (m : M) :=
    if m = addr (row c p) i then priv c i else !(priv c i)
  have pick : ∀ c p, ∃ t, D.mem (.inr t) (row c p) (table c p) := fun _ _ => D.hit _ _
  choose sink hit using pick
  have out : ∀ c p, label (sink c p) = c := by
    intro c p
    apply (unique c _).mp
    simpa [table] using valid _ _ _ (hit c p)
  let f : Sigma P → T := fun s => sink s.1 s.2
  have inj : Function.Injective f := by
    rintro ⟨c,p⟩ ⟨d,q⟩ (h : sink c p = sink d q)
    have eq : c = d := (out c p).symm.trans ((congrArg label h).trans (out d q))
    subst d
    have hq := hit c q
    rw [← h] at hq
    have good := valid _ _ _ (D.cross _ _ _ _ _ (hit c p) hq)
    rw [out] at good
    have same : p = q := by
      apply sep
      intro i hi
      have hi' := (good i hi).trans (((unique c c).mpr rfl) i hi).symm
      by_contra hne
      simp [table, Ne.symm hne] at hi'
    exact congrArg (Sigma.mk c) same
  have hs := Fintype.card_le_of_injective f inj
  rw [Fintype.card_sigma] at hs
  refine ⟨hs, ?_⟩
  have he := D.edges
  rw [Fintype.card_sum] at he ⊢
  omega

#print axioms Forced.bound
end Forced
