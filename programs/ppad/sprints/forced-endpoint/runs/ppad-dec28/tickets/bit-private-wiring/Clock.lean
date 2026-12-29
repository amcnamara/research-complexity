import Std

/- Zero-based clock indices, with zero padding past the last position. -/
namespace PrivateWiring
abbrev Clock := Nat → Bool

def tick (L : Nat) (a : Clock) (i : Nat) : Bool :=
  decide (i < L) && (decide (i = 0) || a (i - 1)) && (decide (i < 2) || a (i - 2))

def back (L : Nat) (a : Clock) (i : Nat) : Bool :=
  decide (i + 1 < L) && a (i + 1)

def time (k : Nat) : Clock := fun i => decide (i < k)

theorem next_time (L k : Nat) (h : k < L) :
    tick L (time k) = time (k+1) ∧ back L (time (k+1)) = time k := by
  constructor <;> funext i <;> apply Bool.eq_iff_iff.mpr <;>
    simp [back, tick, time] <;> omega

theorem clock_edges (L : Nat) (pos : 0 < L) (a b : Clock) :
    tick L a = b ∧ back L b = a ↔ ∃ k, k < L ∧ a = time k ∧ b = time (k+1) := by
  constructor
  · rintro ⟨rfl, h⟩
    have descent (i : Nat) (ha : a i = true) : i + 1 < L ∧ (i = 0 ∨ a (i-1) = true) := by
      have x := (congrFun h i).trans ha
      simp [back, tick] at x
      refine ⟨x.1, ?_⟩
      rcases x.2.2 with hi | hi
      · exact Or.inl (by omega)
      · exact Or.inr hi
    have down (j : Nat) (hj : a j = true) (i : Nat) (hij : i ≤ j) : a i = true := by
      induction j with
      | zero => rwa [show i = 0 by omega]
      | succ j ih =>
        rcases Nat.eq_or_lt_of_le hij with e | e
        · exact e.symm ▸ hj
        · exact ih ((descent _ hj).2.resolve_left (by omega)) (by omega)
    have least (j : Nat) (broken : a j ≠ true) :
        ∃ k, k ≤ j ∧ a k ≠ true ∧ ∀ i, i < k → a i = true := by
      induction j with
      | zero => exact ⟨0, Nat.le_refl _, broken, fun _ hi => by omega⟩
      | succ j ih =>
        by_cases t : a j = true
        · exact ⟨j+1, Nat.le_refl _, broken, fun i hi => down j t i (by omega)⟩
        obtain ⟨k, hk, bad, good⟩ := ih t
        exact ⟨k, by omega, bad, good⟩
    obtain ⟨k, hk, bad, good⟩ := least (L-1) (fun hh => by have := (descent _ hh).1; omega)
    have small : k < L := by omega
    have form : a = time k := by
      funext i
      apply Bool.eq_iff_iff.mpr
      simp only [time, decide_eq_true_eq]
      exact ⟨fun hi => Nat.lt_of_not_le fun e => bad (down i hi k e), good i⟩
    exact ⟨k, small, form, form.symm ▸ (next_time L k small).1⟩
  · rintro ⟨k, hk, rfl, rfl⟩
    exact next_time L k hk

/- Once the clocks agree, each auxiliary control at either end only reads
   controls of strictly smaller rank at the other end. -/
theorem controls {I : Type} (rank : I → Nat) (F G : (I → Bool) → I → Bool)
    (hf : ∀ x y i, (∀ j, rank j < rank i → x j = y j) → F x i = F y i)
    (hg : ∀ x y i, (∀ j, rank j < rank i → x j = y j) → G x i = G y i)
    (a b a' b' : I → Bool) (ab : F a = b) (ba : G b = a) (ab' : F a' = b') (ba' : G b' = a') :
    a = a' ∧ b = b' := by
  have claim (n : Nat) (i : I) (h : rank i < n) : a i = a' i ∧ b i = b' i := by
    induction n generalizing i with
    | zero => omega
    | succ n ih =>
      constructor
      · rw [← ba, ← ba']
        exact hg _ _ i fun j hj => (ih j (by omega)).2
      · rw [← ab, ← ab']
        exact hf _ _ i fun j hj => (ih j (by omega)).1
  exact ⟨funext fun i => (claim (rank i + 1) i (by omega)).1,
    funext fun i => (claim (rank i + 1) i (by omega)).2⟩

#print axioms next_time
#print axioms clock_edges
#print axioms controls
end PrivateWiring
