import Std

/-! Cut each negation to the constant seen at the greatest input. The
output test only needs the producers whose top input was true. -/
namespace TopReview

def Agree (actual top : Nat → Bool) (d : Nat) :=
  ∀ i < d, actual i = top i

def test (top cut : Nat → Bool) (out : Bool) : Nat → Bool
  | 0 => out
  | d+1 => if top d then test top cut out d && cut d else test top cut out d

def gates (top : Nat → Bool) : Nat → Nat
  | 0 => 0
  | d+1 => gates top d + (top d).toNat

theorem charge (top : Nat → Bool) (k s : Nat) (enough : k ≤ s) :
    s - k + gates top k ≤ s := by
  have count (j : Nat) : gates top j ≤ j := by
    induction j with
    | zero => exact Nat.le_refl _
    | succ j ih =>
      have := (top j).toNat_le
      rw [gates]
      omega
  have := count k
  omega

/-- Only the cut DAG needs to be monotone. Correctness of its i-th
producer on a matching prefix follows by topological evaluation. -/
theorem tie (k : Nat) (actual top cut : Nat → Bool) (out frozen : Bool)
    (le : ∀ i < k, cut i = true → top i = true)
    (producer : ∀ i < k, Agree actual top i → cut i = actual i)
    (finish : Agree actual top k → frozen = out) :
    test top cut frozen k = true ↔ Agree actual top k ∧ out = true := by
  have initial (d : Nat) (hd : d ≤ k) :
      test top cut frozen d = true ↔ Agree actual top d ∧ frozen = true := by
    induction d with
    | zero =>
      exact ⟨fun h => ⟨fun i hi => by omega, h⟩, fun h => h.2⟩
    | succ d ih =>
      have prior : d < k := hd
      specialize ih (by omega)
      have extend (same : Agree actual top d) (last : cut d = top d) :
          Agree actual top (d+1) := by
        intro i hi
        rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with lt | rfl
        · exact same i lt
        · exact (producer _ prior same).symm.trans last
      constructor
      · intro h
        have both : test top cut frozen d = true ∧ cut d = top d := by
          rw [test] at h
          cases ht : top d with
          | false =>
            have hc : cut d = false := by
              cases e : cut d with
              | false => rfl
              | true =>
                have hh := le d prior e
                rw [ht] at hh
                contradiction
            exact ⟨by simpa [ht] using h, hc⟩
          | true => simpa [ht] using h
        obtain ⟨same, pass⟩ := ih.mp both.1
        exact ⟨extend same both.2, pass⟩
      · rintro ⟨same, pass⟩
        have prev : Agree actual top d := fun i hi => same i (by omega)
        have hc := (producer d prior prev).trans (same d (by omega))
        rw [test, ih.mpr ⟨prev, pass⟩, hc]
        cases top d <;> rfl
  rw [initial k (Nat.le_refl _)]
  exact ⟨fun h => ⟨h.1, (finish h.1).symm.trans h.2⟩,
         fun h => ⟨h.1, (finish h.1).trans h.2⟩⟩

#print axioms charge
#print axioms tie
end TopReview
