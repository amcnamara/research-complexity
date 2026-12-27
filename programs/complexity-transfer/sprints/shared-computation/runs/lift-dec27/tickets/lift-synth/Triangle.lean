import Std

/-!
Two local obligations in range.md. Finite comparison scores can be replaced
by their ranks in the combined list of scores, preserving strict comparisons.
Small is any predicate on column sets, e.g. density at most eta. No bound on
the number of possible row scores is needed. The range lemma is a premise.
-/
namespace LiftSynth.Triangle

variable {X Y I L : Type}

def slice (a : X → Nat) (b : Y → Nat) (P : Y → Prop) (x : X) (y : Y) : Prop :=
  P y ∧ a x < b y

/-- For one group and pattern, the union of exceptional slices is small. -/
theorem oneCharge (a : X → Nat) (b : Y → Nat) (P : Y → Prop)
    (Small : (Y → Prop) → Prop) (he : Small (fun _ => False)) (rows : List X) :
    Small (fun y => ∃ x ∈ rows, Small (slice a b P x) ∧ slice a b P x y) := by
  suffices h : (∀ x ∈ rows, ¬ Small (slice a b P x)) ∨
      ∃ u ∈ rows, Small (slice a b P u) ∧
        ∀ x ∈ rows, Small (slice a b P x) → a u ≤ a x by
    rcases h with hn | ⟨u,hu,hs,hle⟩
    · refine Eq.mpr (congrArg Small ?_) he
      funext y
      apply propext
      exact ⟨fun ⟨x,hx,sm,_⟩ => hn x hx sm, False.elim⟩
    · refine Eq.mpr (congrArg Small ?_) hs
      funext y
      apply propext
      exact ⟨fun ⟨x,hx,sm,hp,ht⟩ => ⟨hp,Nat.lt_of_le_of_lt (hle x hx sm) ht⟩,
        fun hy => ⟨u,hu,hs,hy⟩⟩
  induction rows with
  | nil => exact Or.inl (by simp)
  | cons x rows ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at *
    by_cases hx : Small (slice a b P x)
    · rcases ih with hn | ⟨u,hu,hs,hle⟩
      · exact .inr ⟨x,.inl rfl,hx,fun _ => Nat.le_refl _,fun z hz s => (hn z hz s).elim⟩
      · rcases Nat.le_total (a x) (a u) with h|h
        · exact .inr ⟨x,.inl rfl,hx,fun _ => Nat.le_refl _,
            fun z hz s => Nat.le_trans h (hle z hz s)⟩
        · exact .inr ⟨u,.inr hu,hs,fun _ => h,hle⟩
    · rcases ih with hn | ⟨u,hu,hs,hle⟩
      · exact .inl ⟨hx,hn⟩
      · exact .inr ⟨u,.inr hu,hs,fun sm => (hx sm).elim,hle⟩

def pattern (read : X → Y → I → L) (live : Y → Prop) (D : X → I → Prop)
    (x : X) (β : I → L) (y : Y) : Prop :=
  live y ∧ ∀ i, D x i → read x y i = β i

/-- The chosen row precedes the pattern quantifier. The supporting rows need
not include that row, need not lie in A, and need not preserve forgotten bits. -/
theorem allBranches (a : X → Nat) (b : Y → Nat) (read : X → Y → I → L)
    (live : Y → Prop) (A : X → Prop) (B : Y → Prop)
    (J : I → Prop) (ρ : I → L) (D : X → I → Prop) (support : X → X → Prop)
    (Small : (Y → Prop) → Prop)
    (old : ∀ x, A x → ∀ y, B y → ∀ i, J i → read x y i = ρ i)
    (ordered : ∀ x, A x → ∀ u, support x u → a u ≤ a x)
    (agree : ∀ x, A x → ∀ u, support x u → ∀ y i, D x i → read u y i = read x y i)
    (survive : ∀ x, A x → ∀ y, B y → live y ∧ a x < b y ∧
      ∀ β, Small (slice a b (pattern read live D x β) x) →
        ¬ slice a b (pattern read live D x β) x y)
    (requests : ∃ x, A x ∧ ∀ β : I → L, ∃ y, B y ∧
      ∀ i, D x i → ¬ J i → read x y i = β i) :
    ∃ x, A x ∧ ∀ β : I → L, (∀ i, D x i → J i → ρ i = β i) →
      ∃ C : Y → Prop, ¬ Small C ∧ (∃ y, B y ∧ C y) ∧
        ∀ u, support x u → ∀ y, C y → live y ∧ a u < b y ∧
          ∀ i, D x i → read u y i = β i := by
  obtain ⟨x,hx,hr⟩ := requests
  refine ⟨x,hx,?_⟩
  intro β hover
  obtain ⟨y,hy,hfree⟩ := hr β
  obtain ⟨hl,ht,hdel⟩ := survive x hx y hy
  have hit : slice a b (pattern read live D x β) x y := by
    refine ⟨⟨hl,?_⟩,ht⟩
    intro i hi
    by_cases h : J i
    · exact (old x hx y hy i h).trans (hover i hi h)
    · exact hfree i hi h
  refine ⟨_,fun sm => hdel β sm hit,⟨y,hy,hit⟩,?_⟩
  rintro u hu v ⟨⟨hv,hβ⟩,hlt⟩
  exact ⟨hv,Nat.lt_of_le_of_lt (ordered x hx u hu) hlt,
    fun i hi => (agree x hx u hu v i hi).trans (hβ i hi)⟩

#print axioms oneCharge
#print axioms allBranches

end LiftSynth.Triangle
