import Signs

/-! Apply the two estimates to a single adaptive policy choosing disjoint pairs.
No independence is required between different edges in the same matching. -/
noncomputable section
namespace PairScores

structure Board (I : Type*) where
  h : I → ℤ
  lower : ∀ i, -1 ≤ h i

def startBoard (I : Type*) : Board I := ⟨fun _ => 64, fun _ => by norm_num⟩

variable {I Ω : Type*} [Fintype Ω] {p : Law Ω} {truth : I → Prop}
  {s : Board I} {t : ℕ}

/-- A live round selects a column and t edges in the column before sampling. -/
structure Batch (p : Law Ω) (truth : I → Prop) (s : Board I) (t : ℕ) where
  active : I → Prop
  val : I → Ω → Bool
  diameter : ∀ i j, active i → truth i → active j → truth j →
    dist p (val i) (val j) ≤ 6/100
  msg : Ω → Bool
  chosen : (∀ i, active i → ¬ truth i) ∨ ∃ j, active j ∧ truth j ∧ msg = val j
  atRow : Fin t → Bool → I
  disjoint : ∀ k l a b, atRow k a = atRow l b → k = l ∧ a = b
  present : ∀ k a, active (atRow k a)
  kept : ∀ k a, 0 < s.h (atRow k a)
  far : ∀ k, 1/4 ≤ dist p (val (atRow k false)) (val (atRow k true))

variable [DecidableEq I]

namespace Batch
variable (b : Batch p truth s t)

def entry (k : Fin t) (a : Bool) := b.val (b.atRow k a)

def delta (r : Ω) (i : I) (k : Fin t) : ℤ :=
  (if i = b.atRow k false then inc (b.entry k false r) (b.entry k true r) (b.msg r) else 0) +
  (if i = b.atRow k true then inc (b.entry k true r) (b.entry k false r) (b.msg r) else 0)

def nextScore (r : Ω) (i : I) := s.h i + ∑ k, b.delta r i k

lemma single (i : I) :
    (∀ r, b.nextScore r i = s.h i) ∨
    ∃ k a, i = b.atRow k a ∧
      ∀ r, b.nextScore r i = s.h i + inc (b.entry k a r) (b.entry k (!a) r) (b.msg r) := by
  by_cases found : ∃ k a, i = b.atRow k a
  · obtain ⟨k, a, rfl⟩ := found
    refine Or.inr ⟨k, a, rfl, fun r => ?_⟩
    have no : ∀ l c, l ≠ k → b.atRow k a ≠ b.atRow l c :=
      fun l c ne eq => ne (b.disjoint k l a c eq).1.symm
    have other : b.atRow k false ≠ b.atRow k true :=
      fun e => Bool.false_ne_true (b.disjoint k k false true e).2
    rw [nextScore, Finset.sum_eq_single k]
    · cases a <;> simp [delta, other, Ne.symm other]
    · intro l _ ne
      simp [delta, no l false ne, no l true ne]
    · simp
  · refine Or.inl fun r => ?_
    have no : ∀ k a, i ≠ b.atRow k a := fun k a e => found ⟨k, a, e⟩
    simp [nextScore, delta, no]

lemma floorBound (r : Ω) (i : I) : -1 ≤ b.nextScore r i := by
  rcases b.single i with idle | ⟨k, a, rfl, act⟩
  · rw [idle]
    exact s.lower i
  · have pos := b.kept k a
    rw [act, inc]
    split
    · omega
    · split <;> omega

def move (r : Ω) : Board I := ⟨b.nextScore r, b.floorBound r⟩

lemma bitLaw (a c m : Bool) : (inc a c m : ℝ) + (inc c a m : ℝ) = -hit a c := by
  cases a <;> cases c <;> cases m <;> norm_num [inc, hit]

variable [Fintype I]

lemma charge (r : Ω) (k : Fin t) :
    ∑ i, (b.delta r i k : ℝ) = -hit (b.entry k false r) (b.entry k true r) := by
  simp only [delta, Int.cast_add, apply_ite Int.cast, Int.cast_zero, Finset.sum_add_distrib]
  simp only [Finset.sum_ite_eq', Finset.mem_univ, if_true]
  exact bitLaw _ _ _

end Batch

def balance [Fintype I] (s : Board I) := ∑ i, ((s.h i : ℝ) + 1)

lemma total [Fintype I] (b : Batch p truth s t) (r : Ω) :
    balance (b.move r) = balance s - ∑ k, hit (b.entry k false r) (b.entry k true r) := by
  have eq : ∀ i, (((b.move r).h i : ℝ) + 1) =
      ((s.h i : ℝ) + 1) + ∑ k, (b.delta r i k : ℝ) := by
    intro i
    simp only [Batch.move, Batch.nextScore, Int.cast_add, Int.cast_sum]
    ring
  unfold balance
  simp only [eq, Finset.sum_add_distrib]
  rw [Finset.sum_comm (f := fun i k => (b.delta r i k : ℝ))]
  simp only [b.charge, Finset.sum_neg_distrib, sub_eq_add_neg]

abbrev Policy (p : Law Ω) (truth : I → Prop) (t : ℕ) :=
  (s : Board I) → Option (Batch p truth s t)

variable (π : Policy p truth t)

def live (x : Board I) := (π x).isSome

def next (x : Board I) (r : Ω) :=
  match π x with
  | none => x
  | some b => b.move r

lemma follows (i : I) (hi : truth i) : Tracks p (next π) (fun x => x.h i) := by
  intro x
  cases action : π x with
  | none => exact Or.inl fun r => by simp [next, action]
  | some b =>
    rcases b.single i with idle | ⟨k, a, rfl, update⟩
    · exact Or.inl fun r => by simp [next, action, Batch.move, idle]
    · refine Or.inr ⟨b.kept k a, b.entry k a, b.entry k (!a), b.msg, ?_, ?_, ?_⟩
      · cases a
        · exact b.far k
        · rw [symmDist]
          exact b.far k
      · rcases b.chosen with none | ⟨j, act, yes, eq⟩
        · exact (none _ (b.present k a) hi).elim
        · rw [eq]
          exact b.diameter _ _ (b.present k a) hi act yes
      · intro r
        simp only [next, action, Batch.move, update]

lemma spends [Fintype I] : Pays p (next π) (live π) balance t where
  balance x := Finset.sum_nonneg fun i _ => by
    have h : (-1 : ℝ) ≤ (x.h i : ℝ) := by exact_mod_cast x.lower i
    linarith
  padded x idle r := by
    cases h : π x <;> simp_all [live, next]
  paid x act := by
    cases h : π x with
    | none => simp [live, h] at act
    | some b =>
      refine ⟨fun k => b.entry k false, fun k => b.entry k true, b.far, fun r => ?_⟩
      simp only [next, h]
      exact total b r

theorem protocol [Fintype I] [Nonempty I] (L : ℕ)
    (large : 26000000 * Fintype.card I ≤ L * t) :
    iterate p (next π) (bit (live π)) L (startBoard I) ≤ 1/100000 ∧
    ∀ i, truth i → iterate p (next π) (lost (fun x => x.h i)) L (startBoard I) < 1/1000000 := by
  constructor
  · refine cap p (spends π) _ _ _ Fintype.card_pos ?_ large
    simp [balance, startBoard]
    ring
  · exact fun i hi => survival p _ _ (follows π i hi) _ rfl L

#print axioms Batch.single
#print axioms total
#print axioms follows
#print axioms spends
#print axioms protocol
end PairScores
