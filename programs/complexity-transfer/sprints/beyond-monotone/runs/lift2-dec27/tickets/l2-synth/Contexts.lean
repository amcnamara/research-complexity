import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Max

/-!
A finite set of contexts per negated producer suffices on a chain.
No assumption that consecutive words differ in a single position.
-/
namespace ProducerCount

variable {k n : ℕ} {X : Type} [Preorder X]

theorem firstChange (f g : Fin k → Bool) (h : f ≠ g) :
    ∃ i, f i ≠ g i ∧ ∀ j, j < i → f j = g j := by
  let S := Finset.univ.filter (fun i => f i ≠ g i)
  have hn : S.Nonempty := by
    by_contra he
    apply h
    funext i
    by_contra hi
    exact he ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩
  refine ⟨S.min' hn, (Finset.mem_filter.mp (S.min'_mem hn)).2, ?_⟩
  intro j hj
  by_contra hj'
  exact (not_le.mpr hj) (S.min'_le j (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj'⟩))

private theorem rise {a b : Bool} (h : a < b) : b = true ∧ a ≠ true := by
  revert a b
  decide

private theorem keep {a b : Bool} (ha : a = true) (h : a ≤ b) : b = true := by
  revert a b
  decide

variable {C : Fin k → Type} [∀ i, Fintype (C i)]

abbrev Test (C : Fin k → Type) (A : Finset (Fin k)) :=
  Σ i : {j // j ∉ A}, C i.val

-- Keep the gates in A verbatim. Count active frozen tests for the remainder.
def active (A : Finset (Fin k)) (test : ∀ i, C i → X → Bool) (x : X) :
    Finset (Test C A) :=
  Finset.univ.filter fun p => test p.1.val p.2 x = true

theorem budget (A : Finset (Fin k))
    (word : X → Fin k → Bool)
    (ctx : ∀ i, X → C i)
    (test : ∀ i, C i → X → Bool)
    (mono : ∀ i c, Monotone (test i c))
    (real : ∀ i x, test i (ctx i x) x = word x i)
    (prior : ∀ i x y, (∀ j, j < i → word x j = word y j) → ctx i x = ctx i y)
    (f : Fin n → X) (chain : Monotone f)
    (different : Function.Injective (word ∘ f)) :
    n ≤ 2 ^ A.card * ((∑ i : {j // j ∉ A}, Fintype.card (C i.val)) + 1) := by
  classical
  let code : Fin n → (↥A → Bool) × Fin (Fintype.card (Test C A) + 1) :=
    fun a => (fun j => word (f a) j.val, ⟨(active A test (f a)).card,
      Nat.lt_succ_of_le (Finset.card_le_univ _)⟩)
  have step : ∀ a b, a < b → code a ≠ code b := by
    intro a b hab he
    have ab := chain hab.le
    have sub : active A test (f a) ⊆ active A test (f b) := by
      intro p hp
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_univ _, ?_⟩
      exact keep (Finset.mem_filter.mp hp).2 (mono p.1.val p.2 ab)
    obtain ⟨i, hi, earlier⟩ := firstChange (word (f a)) (word (f b))
      (fun eq => hab.ne (different eq))
    have out : i ∉ A := fun ha => hi (congrFun (congrArg Prod.fst he) ⟨i, ha⟩)
    let p : Test C A := ⟨⟨i,out⟩, ctx i (f a)⟩
    have strict : test i (ctx i (f a)) (f a) < test i (ctx i (f a)) (f b) := by
      refine lt_of_le_of_ne (mono _ _ ab) ?_
      rw [real, prior i _ _ earlier, real]
      exact hi
    have proper : active A test (f a) ⊂ active A test (f b) := by
      apply (Finset.ssubset_iff_of_subset sub).mpr
      refine ⟨p, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩, ?_⟩
      · exact (rise strict).1
      · exact fun hp => (rise strict).2 (Finset.mem_filter.mp hp).2
    exact (Finset.card_lt_card proper).ne (congrArg (fun z => z.2.val) he)
  have inj : Function.Injective code := by
    intro a b eq
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact step a b h eq
    · exact step b a h eq.symm
  simpa only [Fintype.card_fin, Fintype.card_prod, Fintype.card_fun,
    Fintype.card_bool, Fintype.card_coe, Test, Fintype.card_sigma] using
      Fintype.card_le_of_injective code inj

theorem reversed {I : Type} [Fintype I] (x y : Fin n → X) (label : Fin n → I)
    (cross : ∀ i j, i < j → y i ≤ x j)
    (safe : ∀ i j, label i = label j → ¬ y i ≤ x j) :
    n ≤ Fintype.card I := by
  have inj : Function.Injective label := by
    intro i j eq
    by_contra ne
    rcases lt_or_gt_of_ne ne with h | h
    · exact safe i j eq (cross i j h)
    · exact safe j i eq.symm (cross j i h)
  simpa only [Fintype.card_fin] using Fintype.card_le_of_injective label inj

-- A directed graph of allowed dependencies, and distinct candidate words.
-- Earlier and later ranks need not be adjacent.
variable (pred : Fin k → Fin k → Prop) (w : Fin n → Fin k → Bool)

def allowed : Prop :=
  ∀ t u, t ≤ u → ∀ i, w t i = true → w u i = false →
    ∃ j, pred i j ∧ w t j = false ∧ w u j = true

-- The raw threshold tests the rank. A term can ask for earlier complements only.
def gate (i : Fin k) (u : Fin n) : Prop :=
  ∃ t, t ≤ u ∧ w t i = true ∧ ∀ j, pred i j → w t j = false → w u j = false

theorem trace (h : allowed pred w) (i : Fin k) (u : Fin n) :
    gate pred w i u ↔ w u i = true := by
  constructor
  · rintro ⟨t, le, onBit, req⟩
    apply Bool.eq_true_of_not_eq_false
    intro offBit
    obtain ⟨j, edge, old, newBit⟩ := h t u le i onBit offBit
    exact Bool.false_ne_true ((req j edge old).symm.trans newBit)
  · exact fun bit => ⟨u, le_rfl, bit, fun _ _ h' => h'⟩

-- On the output side all complemented gates are available.
-- The number a of other ones is at most the total weight u.
theorem invert (h : allowed pred w) (earlier : ∀ i j, pred i j → j < i)
    (inj : Function.Injective w) (u : Fin n) (a : ℕ) (bound : a ≤ u.val) :
    (∃ t : Fin n, t.val ≤ a ∧ ∀ j, w t j = false → w u j = false) ↔ a = u.val := by
  constructor
  · rintro ⟨t, le, keepOff⟩
    have same : w t = w u := by
      by_contra diff
      obtain ⟨i, hi, pre⟩ := firstChange _ _ diff
      cases old : w t i with
      | false => exact hi (old.trans (keepOff i old).symm)
      | true =>
        have offBit := Bool.eq_false_of_not_eq_true (b := w u i)
          (fun e => hi (old.trans e.symm))
        obtain ⟨j, edge, zero, one⟩ := h t u (le.trans bound) i old offBit
        exact Bool.false_ne_true (zero.symm.trans ((pre j (earlier i j edge)).trans one))
    exact Nat.le_antisymm bound ((inj same) ▸ le)
  · exact fun eq => ⟨u, eq.ge, fun _ z => z⟩

-- A threshold term for each positive rank also works on a partial domain.
-- At a higher rank the test of the old complementary bits must fail.
theorem decode {Y : Type} [Preorder Y]
    (h : allowed pred w) (earlier : ∀ i j, pred i j → j < i)
    (inj : Function.Injective w) (r : Y → Fin n) (mono : Monotone r)
    (out : Y → Bool) (tie : ∀ x y, x ≤ y → r x = r y → out x = true → out y = true)
    (y : Y) :
    (∃ x, x ≤ y ∧ out x = true ∧ ∀ j, w (r x) j = false → w (r y) j = false) ↔
      out y = true := by
  constructor
  · rintro ⟨x, le, yes, guard⟩
    apply tie x y le _ yes
    exact Fin.ext ((invert pred w h earlier inj (r y) (r x).val (mono le)).mp
      ⟨r x, le_rfl, guard⟩)
  · exact fun yes => ⟨y, le_rfl, yes, fun _ hx => hx⟩

#print axioms decode
#print axioms trace
#print axioms invert
#print axioms budget
#print axioms reversed
end ProducerCount
