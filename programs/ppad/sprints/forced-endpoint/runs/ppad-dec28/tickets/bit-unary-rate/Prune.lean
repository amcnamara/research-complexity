import Mathlib.Data.Rat.Cast.Order
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Cut only the coordinates on the outside of a small retained set.
   Leaves keeping no product pattern need no charge. -/
namespace Pruning

open Function Finset
variable {I J : Type} [DecidableEq I]

/-- none means that the corresponding variable is omitted. -/
abbrev Mask (I J : Type) := J → I → Option Bool

def step (p : Mask I J) (T : Finset J) (i : I) (b : Bool) : Finset J :=
  T.filter fun j => p j i ≠ some (!b)

def misses (p : Mask I J) (T : Finset J) (i : I) : ℕ :=
  (T.filter fun j => p j i = none).card

omit [DecidableEq I] in
lemma split (p : Mask I J) (T : Finset J) (i : I) :
    (step p T i false).card + (step p T i true).card = T.card + misses p T i := by
  have e (P : J → Prop) [DecidablePred P] :
      (T.filter P).card = ∑ j ∈ T, if P j then 1 else 0 := by
    simp
  unfold step misses
  simp only [e]
  conv =>
    rhs
    lhs
    rw [show T.card = ∑ _j ∈ T, 1 by simp]
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun j _ => ?_
  cases p j i with
  | none => rfl
  | some b => cases b <;> rfl

omit [DecidableEq I] in
lemma average (p : Mask I J) {X : Finset I} (T : Finset J) (d : ℚ)
    (n : X.Nonempty) (h : ∀ j ∈ T,
       (((X.filter fun i => p j i = none).card : ℕ) : ℚ) ≤ d * X.card) :
    ∃ i ∈ X, (misses p T i : ℚ) ≤ d * T.card := by
  classical
  have sum_eq : ∑ i ∈ X, (misses p T i : ℚ) =
      ∑ j ∈ T, ((X.filter fun i => p j i = none).card : ℚ) := by
    simp only [misses, natCast_card_filter]
    exact sum_comm
  by_contra! all
  have lt := sum_lt_sum_of_nonempty n all
  have le := sum_le_sum h
  rw [sum_eq, sum_const, nsmul_eq_mul] at lt
  rw [sum_const, nsmul_eq_mul] at le
  linarith

lemma square_bound (a b u d : ℚ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (e : a ≤ u) (g : b ≤ u) (t : a+b ≤ u+d*u) :
    a^2+b^2 ≤ (1+d^2)*u^2 := by
  rcases le_total (a+b) u with h|h
  · nlinarith [sq_nonneg (d*u), mul_nonneg ha hb, mul_self_le_mul_self (add_nonneg ha hb) h]
  have aux := mul_self_le_mul_self (sub_nonneg.mpr h) (show a+b-u ≤ d*u by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr g)]

/-- The final number records retained leaves. -/
inductive Tree (p : Mask I J) (k : ℕ) : Finset I → Finset J → ℕ → Prop
  | dead (X) : Tree p k X ∅ 0
  | keep {X T} (small : X.card ≤ k) : Tree p k X T 1
  | fork {X T i a b} (hi : i ∈ X)
      (l : Tree p k (X.erase i) (step p T i false) a)
      (r : Tree p k (X.erase i) (step p T i true) b) : Tree p k X T (a+b)

theorem build (p : Mask I J) (X : Finset I) (T : Finset J) (k : ℕ) (d : ℚ)
    (few : ∀ Y ⊆ X, k < Y.card → ∀ j ∈ T,
      (((Y.filter fun i => p j i = none).card : ℕ) : ℚ) ≤ d * Y.card) :
    ∃ l, Tree p k X T l ∧ (l : ℚ) ≤ (1+d^2)^X.card * (T.card : ℚ)^2 := by
  have big : (1:ℚ) ≤ 1+d^2 := le_add_of_nonneg_right (sq_nonneg _)
  induction X using Finset.strongInductionOn generalizing T with
  | _ X ih =>
    by_cases emp : T = ∅
    · subst T; exact ⟨0, .dead _, by simp⟩
    by_cases small : X.card ≤ k
    · refine ⟨1, .keep small, ?_⟩
      have t : (1:ℚ) ≤ T.card := by exact_mod_cast card_pos.mpr (nonempty_iff_ne_empty.mpr emp)
      rw [Nat.cast_one]
      exact one_le_mul_of_one_le_of_one_le (one_le_pow₀ big) (one_le_pow₀ t)
    have h := lt_of_not_ge small
    obtain ⟨i,hi,hm⟩ := average p T d (card_pos.mp (Nat.zero_lt_of_lt h))
      (few X (Subset.refl X) h)
    have below (b : Bool) : step p T i b ⊆ T := filter_subset _ _
    have child (b : Bool) := ih (X.erase i) (erase_ssubset hi) (step p T i b)
      (fun Y hy sz j hj => few Y (hy.trans (erase_subset _ _)) sz j (below b hj))
    obtain ⟨l,tl,hl⟩ := child false
    obtain ⟨r,tr,hr⟩ := child true
    have sub (b : Bool) : ((step p T i b).card : ℚ) ≤ T.card := by
      exact_mod_cast card_le_card (below b)
    have total : ((step p T i false).card : ℚ) + (step p T i true).card ≤
        (T.card : ℚ) + d * T.card := by
      rw [← Nat.cast_add, split, Nat.cast_add]
      exact add_le_add_left hm _
    have sq := square_bound _ _ _ d (Nat.cast_nonneg _) (Nat.cast_nonneg _)
      (sub false) (sub true) total
    refine ⟨l+r, .fork hi tl tr, ?_⟩
    rw [Nat.cast_add]
    refine (add_le_add hl hr).trans ?_
    rw [← mul_add]
    conv =>
      rhs
      rw [← card_erase_add_one hi, pow_succ, mul_assoc]
    exact mul_le_mul_of_nonneg_left sq (pow_nonneg (le_trans (by decide) big) _)

#print axioms build

abbrev Score (I : Type) := Finset I → (I → Bool) → ℚ

/-- The signs give zero pins a positive sign and one pins a negative sign. -/
def Expands (F : Score I) : Prop :=
  ∀ X i, i ∈ X → ∀ a, F X a =
    F (X.erase i) (update a i false) - F (X.erase i) (update a i true)

variable {F : Score I}

lemma descend {X : Finset I} {i : I} (hi : i ∈ X) {x a : I → Bool} {b : Bool}
    (h : ∀ j, j ∉ X.erase i → x j = update a i b j) :
    x i = b ∧ ∀ j, j ∉ X → x j = a j := by
  constructor
  · simpa using h i (by simp)
  · intro j hj
    have e : j ≠ i := fun r => hj (r.symm ▸ hi)
    simpa [update_of_ne e] using h j (by simp [hj])

lemma zero_region (law : Expands F) (X : Finset I) (a : I → Bool)
    (gone : ∀ x : I → Bool, (∀ i, i ∉ X → x i = a i) → F ∅ x = 0) :
    F X a = 0 := by
  induction X using Finset.strongInductionOn generalizing a with
  | _ X ih =>
    by_cases h : X = ∅
    · subst X; exact gone a (fun _ _ => rfl)
    obtain ⟨i,hi⟩ := nonempty_iff_ne_empty.mpr h
    have child (b : Bool) : F (X.erase i) (update a i b) = 0 :=
      ih _ (erase_ssubset hi) _ fun x hx => gone x (descend hi hx).2
    rw [law X i hi, child, child, sub_self]

/-- The retained leaves are allowed to cover extra assignments.
    The input estimate concerns all faces with at most k free outside bits. -/
theorem sound {p : Mask I J} {k l : ℕ} {X : Finset I} {T : Finset J}
    (tree : Tree p k X T l) (law : Expands F) (a : I → Bool)
    (live : ∀ x : I → Bool, (∀ i, i ∉ X → x i = a i) → F ∅ x ≠ 0 →
      ∃ j ∈ T, ∀ i ∈ X, p j i ≠ some (!(x i)))
    (K : ℚ) (endbound : ∀ Y ⊆ X, Y.card ≤ k → ∀ y, |F Y y| ≤ K) :
    |F X a| ≤ l * K := by
  induction tree generalizing a with
  | dead X =>
    have z := zero_region law X a (fun x e => by
      by_contra q
      obtain ⟨j,hj,_⟩ := live x e q
      simp at hj)
    simp [z]
  | keep small => simpa using endbound _ (Subset.refl _) small a
  | @fork X T i s t hi _ _ ih jh =>
    have fits (b : Bool) (x : I → Bool)
        (e : ∀ k, k ∉ X.erase i → x k = update a i b k) (ne : F ∅ x ≠ 0) :
        ∃ j ∈ step p T i b, ∀ k ∈ X.erase i, p j k ≠ some (!(x k)) := by
      obtain ⟨y,g⟩ := descend hi e
      obtain ⟨j,hj,h⟩ := live x g ne
      exact ⟨j,mem_filter.mpr ⟨hj,by simpa [y] using h i hi⟩,
        fun k hk => h k (mem_of_mem_erase hk)⟩
    have base := fun (Y : Finset I) (hy : Y ⊆ X.erase i) =>
      endbound Y (hy.trans (erase_subset i X))
    rw [law X i hi, Nat.cast_add, add_mul]
    exact (abs_sub _ _).trans (add_le_add (ih _ (fits false) base) (jh _ (fits true) base))

#print axioms sound
end Pruning
