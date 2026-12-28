import Mathlib.Data.Nat.Find

/- Refute r i records a completed refutation of index i by stage r.
   The sentinel r+1 is used when the prefix 0,...,r is exhausted. -/
namespace TallyGap
open scoped Classical

theorem clearPrefix (Refute : ℕ → ℕ → Prop) (j : ℕ)
    (each : ∀ i < j, ∃ n, ∀ r ≥ n, Refute r i) :
    ∃ n, ∀ r ≥ n, ∀ i < j, Refute r i := by
  induction j with
  | zero => exact ⟨0, fun _ _ _ h => by omega⟩
  | succ j ih =>
    obtain ⟨n, hn⟩ := ih (fun i hi => each i (by omega))
    obtain ⟨m, hm⟩ := each j (by omega)
    refine ⟨max n m, ?_⟩
    intro r hr i hi
    by_cases eq : i = j
    · subst i
      exact hm r (by omega)
    · exact hn r (by omega) i (by omega)

theorem fallback (Refute : ℕ → ℕ → Prop) (r : ℕ) :
    ∃ i, (i ≤ r ∧ ¬Refute r i) ∨ i = r+1 :=
  ⟨r+1, Or.inr rfl⟩

noncomputable def pick (Refute : ℕ → ℕ → Prop) (r : ℕ) : ℕ :=
  Nat.find (fallback Refute r)

theorem stabilize {Good : ℕ → Prop} {Refute : ℕ → ℕ → Prop}
    (existsGood : ∃ i, Good i)
    (sound : ∀ r i, Refute r i → ¬Good i)
    (exhaust : ∀ i, ¬Good i → ∃ n, ∀ r ≥ n, Refute r i) :
    ∃ j, Good j ∧ ∃ n, ∀ r ≥ n, pick Refute r = j := by
  let j := Nat.find existsGood
  have good : Good j := Nat.find_spec existsGood
  obtain ⟨n, hn⟩ := clearPrefix Refute j (fun i hi =>
    exhaust i (Nat.find_min existsGood hi))
  refine ⟨j, good, max n j, ?_⟩
  intro r hr
  apply (Nat.find_eq_iff (fallback Refute r)).2
  refine ⟨Or.inl ⟨by omega, fun h => sound r j h good⟩, ?_⟩
  intro i hi hit
  rcases hit with ⟨_, survives⟩ | sentinel
  · exact survives (hn r (by omega) i hi)
  · omega

#print axioms clearPrefix
#print axioms stabilize
end TallyGap
