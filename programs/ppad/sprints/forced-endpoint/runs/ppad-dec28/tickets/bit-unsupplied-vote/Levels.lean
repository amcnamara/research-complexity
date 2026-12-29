import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat

/- A nonempty graph level and positive existential levels. An incorrect
vote at any occupied level forces a correct vote one step higher.
No constraint is made on gaps, repetitions, or lower mixed levels. -/
namespace VoteLevels
open Finset

variable (A : ℕ → Bool → Prop)

def Peak (r : ℕ) (v : Bool) : Prop :=
  A r v ∧ ∀ i c, A i c → i ≤ r ∧ (i = r → c = v)

theorem peak (k : ℕ) (v : Bool)
    (base : ∃ c, A 0 c)
    (cap : ∀ i c, A i c → i ≤ k)
    (grow : ∀ i c, A i c → c ≠ v → A (i+1) v) :
    ∃ r ≤ k, Peak A r v := by
  classical
  let active := (range (k+1)).filter fun i => ∃ c, A i c
  have ne : active.Nonempty := ⟨0, mem_filter.mpr ⟨mem_range.mpr (by omega),base⟩⟩
  let r := active.max' ne
  obtain ⟨_,c,hc⟩ := mem_filter.mp (max'_mem active ne)
  have high (i d) (hi : A i d) : i ≤ r := by
    exact le_max' active i (mem_filter.mpr
      ⟨mem_range.mpr (Nat.lt_succ_of_le (cap i d hi)),d,hi⟩)
  have ok (d) (h : A r d) : d = v := by
    by_contra bad
    have := high _ _ (grow r d h bad)
    omega
  have top : A r v := (ok c hc) ▸ hc
  refine ⟨r,cap r v top,top,fun i d hi => ⟨high i d hi, ?_⟩⟩
  intro eq
  subst i
  exact ok d hi

/-- Test the desired bit somewhere in the suffix beginning at i. -/
def Hit (f : ℕ → Bool) (i : ℕ) : Prop :=
  ∃ j, i ≤ j ∧ A j (f i)

def Last (f : ℕ → Bool) (i : ℕ) : Prop :=
  Hit A f i ∧ ∀ j, Hit A f j → j ≤ i

/-- With k+1 parallel replies, either the last hit decodes correctly
or the set is empty and the opposite of the initial bit is correct. -/
theorem decode {r : ℕ} {v : Bool} (p : Peak A r v)
    (f : ℕ → Bool) (flip : ∀ i, f (i+1) = !(f i)) :
    (∃ i, Last A f i ∧ f i = v) ∨ ((∀ i, ¬Hit A f i) ∧ (!f 0) = v) := by
  have bound (i) (hi : Hit A f i) : i ≤ r ∧ (i = r → f i = v) := by
    obtain ⟨j,ij,h⟩ := hi
    obtain ⟨jr,e⟩ := p.2 _ _ h
    exact ⟨by omega, fun _ => e (by omega)⟩
  by_cases e : f r = v
  · exact Or.inl ⟨r, ⟨⟨r, le_rfl, e.symm ▸ p.1⟩, fun j h => (bound j h).1⟩, e⟩
  cases r with
  | zero =>
    right
    constructor
    · intro i h
      have hh := bound i h
      have z : i = 0 := by omega
      exact e (z ▸ hh.2 z)
    · cases h : f 0 <;> cases v <;> simp_all
  | succ t =>
    left
    have good : f t = v := by
      rw [flip] at e
      cases h : f t <;> cases v <;> simp_all
    refine ⟨t, ⟨⟨t+1, by omega, good.symm ▸ p.1⟩, ?_⟩, good⟩
    intro j h
    obtain ⟨b,d⟩ := bound j h
    have ne : j ≠ t+1 := by
      intro eq
      exact e (eq ▸ d eq)
    omega

#print axioms peak
#print axioms decode
end VoteLevels
