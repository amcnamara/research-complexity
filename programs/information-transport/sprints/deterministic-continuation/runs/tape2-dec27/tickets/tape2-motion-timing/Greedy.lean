import Std

/- Half-open periods [a,t) using cumulative crossings at configurations.
   Each step increments any given incident edge by at most one.
   Only one moving boundary is treated here. Its mate is priced separately. -/
namespace Greedy

variable {E : Type}

def Ready (F : E → Nat → Nat) (b a t : Nat) : Prop :=
  ∀ e, F e a + b ≤ F e t

private theorem first {P : Nat → Prop} {t : Nat} (ok : ∃ k, k ≤ t ∧ P k) :
    ∃ j, j ≤ t ∧ P j ∧ ∀ k, k < j → ¬ P k := by
  induction t with
  | zero =>
    obtain ⟨k, hk, good⟩ := ok
    exact ⟨k, hk, good, by intro q hq; omega⟩
  | succ t ih =>
    by_cases before : ∃ k, k ≤ t ∧ P k
    · obtain ⟨k, hk, pk, small⟩ := ih before
      exact ⟨k, by omega, pk, small⟩
    · obtain ⟨j, hj, pj⟩ := ok
      refine ⟨j, hj, pj, ?_⟩
      intro k hk pk
      exact before ⟨k, by omega, pk⟩

inductive Full (F : E → Nat → Nat) (b : Nat) : Nat → Nat → Nat → Prop where
  | zero {a t} (endOK : a ≤ t) : Full F b 0 a t
  | next {a j t m} (more : a < j) (good : Ready F b a j)
      (earliest : ∀ k, a ≤ k → k < j → ¬ Ready F b a k)
      (rest : Full F b m j t) : Full F b (m+1) a t

/-- In a plan each tuple is a boundary, its start and its end.
    Even a length-zero remainder is permitted. -/
inductive Plan (F : E → Nat → Nat) (b : Nat) :
    Nat → Nat → List (E × Nat × Nat) → Prop where
  | tail {a t e} (endOK : a ≤ t) (low : F e t < F e a + b) :
      Plan F b a t [(e,a,t)]
  | next {a j t e rest} (more : a < j) (good : Ready F b a j)
      (price : F e j = F e a + b) (land : F e (j-1) + 1 = F e j)
      (later : Plan F b j t rest) : Plan F b a t ((e,a,j) :: rest)

theorem dichotomy [Nonempty E] {F : E → Nat → Nat} {b a t : Nat}
    (unit : ∀ e k, F e (k+1) ≤ F e k + 1) (positive : 0 < b) (endOK : a ≤ t)
    (m : Nat) :
    Full F b m a t ∨ (∃ cuts, Plan F b a t cuts ∧ cuts.length ≤ m) := by
  induction m generalizing a with
  | zero => exact .inl (.zero endOK)
  | succ m ih =>
    by_cases avail : ∃ j, j ≤ t ∧ a ≤ j ∧ Ready F b a j
    · obtain ⟨j, hj, ⟨aj, good⟩, minimal⟩ := first avail
      have strict : a < j := by
        obtain ⟨e⟩ := ‹Nonempty E›
        have h := good e
        by_cases eq : a = j
        · rw [eq] at h
          omega
        · omega
      have earliest : ∀ k, a ≤ k → k < j → ¬ Ready F b a k :=
        fun k lower upper ready => minimal k upper ⟨lower, ready⟩
      rcases ih hj with many | few
      · exact .inl (.next strict good earliest many)
      · obtain ⟨cuts, rest, short⟩ := few
        have prev := earliest (j-1) (by omega) (by omega)
        unfold Ready at prev
        obtain ⟨e, h⟩ := Classical.not_forall.mp prev
        have cross := unit e (j-1)
        rw [show j-1+1 = j by omega] at cross
        have done := good e
        exact .inr ⟨(e,a,j) :: cuts,
          .next strict good (by omega) (by omega) rest, by simp; omega⟩
    · have low : ¬ Ready F b a t := fun h => avail ⟨t, Nat.le_refl t, endOK, h⟩
      unfold Ready at low
      obtain ⟨e, h⟩ := Classical.not_forall.mp low
      exact .inr ⟨[(e,a,t)], .tail endOK (by omega), by simp⟩

def cost (F : E → Nat → Nat) (cuts : List (E × Nat × Nat)) :=
  (cuts.map (fun (e,a,t) => F e t - F e a)).sum

theorem price {F : E → Nat → Nat} {b a t m : Nat} {cuts : List (E × Nat × Nat)}
    (positive : 0 < b) (plan : Plan F b a t cuts) (short : cuts.length ≤ m) :
    cost F cuts < m * b := by
  have exactCap : cost F cuts < cuts.length * b := by
    clear short
    induction plan with
    | tail endOK low =>
      simp [cost]
      omega
    | next more good amount land rest ih =>
      simp only [cost, List.map_cons, List.sum_cons, List.length_cons,
        Nat.add_mul, Nat.one_mul] at *
      omega
  exact Nat.lt_of_lt_of_le exactCap (Nat.mul_le_mul_right b short)

#print axioms dichotomy
#print axioms price
end Greedy
