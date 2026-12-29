import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.ModEq

open Finset
namespace PrescribedLoss

structure Slot where
  level : ℕ
  index : ℕ
deriving DecidableEq

def len (D : Slot) : ℕ := 2 ^ D.level
def start (D : Slot) : ℕ := len D * D.index
def stop (D : Slot) : ℕ := start D + len D
def expn (D : Slot) : ℕ := 6 * start D + 5 * len D

theorem lenPos (D : Slot) : 0 < len D :=
  Nat.pow_pos (by decide)

theorem gap {a b m : ℕ} (ha : m ∣ a) (hb : m ∣ b) (h : a < b) : a + m ≤ b := by
  have := Nat.le_of_dvd (show 0 < b - a by omega) (Nat.dvd_sub hb ha)
  omega

theorem lenDvd {D E : Slot} (h : D.level ≤ E.level) : len D ∣ len E :=
  pow_dvd_pow _ h

theorem startDvd (D : Slot) : len D ∣ start D := dvd_mul_right _ _

theorem stopDvd (D : Slot) : len D ∣ stop D := Nat.dvd_add (startDvd D) (dvd_refl _)

/-- Crossing the upper boundary from inside forces a strict ancestor. -/
theorem crosses {D E : Slot} (l : start E < stop D) (r : stop D < stop E) :
    start E ≤ start D ∧ 2 * len D ≤ len E := by
  have ord : D.level < E.level := by
    by_contra! h
    have step := gap (startDvd E) ((lenDvd h).trans (stopDvd D)) l
    unfold stop at r step
    omega
  constructor
  · by_contra hn
    have h : start D < start E := by omega
    have step := gap (startDvd D) ((lenDvd ord.le).trans (startDvd E)) h
    unfold stop at l
    omega
  · have u := Nat.le_of_dvd (lenPos E)
      (show 2^(D.level+1) ∣ len E from pow_dvd_pow _ ord)
    rw [pow_succ, Nat.mul_comm] at u
    exact u

/-- The buffer in (4) puts all ancestor starts before the first gain. -/
theorem earlier {D E : Slot} (l : start E < stop D) (r : stop D < stop E)
    {u v : ℕ} (hu : start D < u + 2 * len D) (hv : v + len E ≤ start E) : v < u := by
  obtain ⟨a,b⟩ := crosses l r
  omega

theorem expForm (D : Slot) : expn D = len D * (6 * D.index + 5) := by
  unfold expn start
  ring

theorem smallerPower {D E : Slot} (h : D.level < E.level) : expn D ≠ expn E := by
  intro eq
  have q : 2^(D.level+1) ∣ expn E :=
    (pow_dvd_pow 2 h).trans (by rw [expForm]; exact dvd_mul_right _ _)
  rw [← eq, pow_succ, expForm, ← show len D = 2^D.level from rfl] at q
  obtain ⟨t,ht⟩ := q
  rw [Nat.mul_assoc] at ht
  have := Nat.eq_of_mul_eq_mul_left (lenPos D) ht
  omega

theorem distinct : Function.Injective expn := by
  intro D E h
  have leq : D.level = E.level := by
    rcases lt_trichotomy D.level E.level with l|e|r
    · exact False.elim (smallerPower l h)
    · exact e
    · exact False.elim (smallerPower r h.symm)
  have dl : len D = len E := by unfold len; rw [leq]
  rw [expForm, expForm, ← dl] at h
  have := Nat.eq_of_mul_eq_mul_left (lenPos D) h
  have ix : D.index = E.index := by omega
  cases D
  cases E
  simp_all

theorem series (n : ℕ) : ∑ i ∈ range n, 2^i < 2^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_succ]
    omega

def price (R : Slot → ℕ) (D : Slot) := 2^(6*start D) * R D

/-- All terms with end at most B together occupy less than the modulus. -/
theorem lowSum (s : Finset Slot) (B : ℕ) (R : Slot → ℕ)
    (below : ∀ D ∈ s, stop D ≤ B)
    (cap : ∀ D ∈ s, R D ≤ 2^(5*len D)) :
    ∑ D ∈ s, price R D < 2^(6*B) := by
  have sub : s.image expn ⊆ range (6*B) := by
    intro e he
    obtain ⟨D,hD,rfl⟩ := mem_image.mp he
    have h := below D hD
    have p := lenPos D
    unfold stop at h
    unfold expn
    rw [mem_range]
    omega
  calc
    _ ≤ ∑ D ∈ s, 2^(expn D) := by
      apply sum_le_sum
      intro D hD
      rw [expn, pow_add]
      exact Nat.mul_le_mul_left _ (cap D hD)
    _ = ∑ i ∈ s.image expn, 2^i := by
      rw [sum_image (fun _ _ _ _ h => distinct h)]
    _ ≤ ∑ i ∈ range (6*B), 2^i := sum_le_sum_of_subset sub
    _ < _ := series _

/-- The sole early gain, with equal group parity, forces a strict drop. -/
theorem rankDrop (X Y : Finset ℕ) (rank : ℕ → ℕ) (i : ℕ)
    (add : i ∈ Y) (old : i ∉ X)
    (same : Y.card % 2 = X.card % 2)
    (only : ∀ p ∈ Y, p ≠ i → p ∈ X)
    (lost : ∀ p ∈ X, p ∉ Y → rank i < rank p) :
    ∑ p ∈ Y, rank p < ∑ p ∈ X, rank p := by
  have sub : Y.erase i ⊆ X := by
    intro p hp
    obtain ⟨ne,mem⟩ := mem_erase.mp hp
    exact only p mem ne
  have ss : Y.erase i ⊂ X := by
    refine ⟨sub,fun rev => ?_⟩
    have eq := congrArg card (Subset.antisymm sub rev)
    rw [card_erase_of_mem add] at eq
    have := card_pos.mpr (show Y.Nonempty from ⟨i,add⟩)
    omega
  obtain ⟨p,hp,notMem⟩ := exists_of_ssubset ss
  have ne : p ≠ i := by rintro rfl; contradiction
  have diff := lost p hp (fun m => notMem (mem_erase.mpr ⟨ne,m⟩))
  have small : Y.erase i ⊆ X.erase p := by
    intro q hq
    exact mem_erase.mpr ⟨by rintro rfl; contradiction, sub hq⟩
  have total := sum_le_sum_of_subset (f := rank) small
  rw [← sum_erase_add Y rank add, ← sum_erase_add X rank hp]
  omega

/-- Equality of the global sums rules out a strict drop at one slot if
all the other slots ending by that boundary weakly decrease and all
strictly crossing slots agree. Starts to the right have no condition. -/
theorem noCancellation (s : Finset Slot) (D : Slot) (X Y : Slot → ℕ)
    (here : D ∈ s)
    (cap : ∀ E ∈ s, X E ≤ 2^(5*len E))
    (drop : Y D < X D)
    (weak : ∀ E ∈ s, stop E ≤ stop D → Y E ≤ X E)
    (fixed : ∀ E ∈ s, start E < stop D → stop D < stop E → X E = Y E) :
    ∑ E ∈ s, price X E ≠ ∑ E ∈ s, price Y E := by
  intro equal
  let B := stop D
  let lo := s.filter (fun E => stop E ≤ B)
  let hi := s.filter (fun E => ¬stop E ≤ B)
  have bound := lowSum lo B X (fun _ h => (mem_filter.mp h).2)
    (fun E h => cap E (mem_filter.mp h).1)
  have fall : ∑ E ∈ lo, price Y E < ∑ E ∈ lo, price X E := by
    apply sum_lt_sum
    · intro E hE
      obtain ⟨e,b⟩ := mem_filter.mp hE
      exact Nat.mul_le_mul_left _ (weak E e b)
    · exact ⟨D,mem_filter.mpr ⟨here,le_rfl⟩,Nat.mul_lt_mul_of_pos_left drop
        (Nat.pow_pos (by decide))⟩
  have high : ∑ E ∈ hi, price X E ≡ ∑ E ∈ hi, price Y E [MOD 2^(6*B)] := by
    unfold Nat.ModEq
    rw [sum_nat_mod, sum_nat_mod hi _ (price Y)]
    apply congrArg (· % 2^(6*B))
    apply sum_congr rfl
    intro E he
    obtain ⟨e,h⟩ := mem_filter.mp he
    by_cases left : start E < B
    · rw [price, price, fixed E e left (Nat.lt_of_not_ge h)]
    · have divides : 2^(6*B) ∣ 2^(6*start E) := pow_dvd_pow _ (by omega)
      unfold price
      rw [Nat.mod_eq_zero_of_dvd (divides.trans (dvd_mul_right _ (X E))),
          Nat.mod_eq_zero_of_dvd (divides.trans (dvd_mul_right _ (Y E)))]
  have both : (∑ E ∈ lo, price X E) + ∑ E ∈ hi, price X E ≡
      (∑ E ∈ lo, price Y E) + ∑ E ∈ hi, price Y E [MOD 2^(6*B)] := by
    unfold lo hi
    rw [sum_filter_add_sum_filter_not, sum_filter_add_sum_filter_not, equal]
  have low := high.add_right_cancel both
  unfold Nat.ModEq at low
  rw [Nat.mod_eq_of_lt bound, Nat.mod_eq_of_lt (lt_trans fall bound)] at low
  exact (ne_of_lt fall) low.symm

def score (W : Finset ℕ) (part : Slot → Finset ℕ) (rank : ℕ → ℕ) (D : Slot) : ℕ :=
  ∑ p ∈ part D ∩ W, rank p

/-- Instantiation on the two actual words, represented by their sets of ones.
The parameters u give budgets before starts. Before and after are the two
order implications of monotonicity of the prefix packing. -/
theorem forbid (s : Finset Slot) (D : Slot) (u rank : ℕ → ℕ)
    (part : Slot → Finset ℕ) (X Y : Finset ℕ) (i j : ℕ)
    (here : D ∈ s) (atD : i ∈ part D)
    (unique : ∀ E ∈ s, i ∈ part E → E = D)
    (first : start D < u i + 2 * len D)
    (buffer : ∀ E ∈ s, ∀ p ∈ part E, u p + len E ≤ start E)
    (before : ∀ p ∈ s.biUnion part, u p < u i → p < i)
    (after : ∀ p ∈ s.biUnion part, u p < stop D → p < j)
    (ordered : ∀ p ∈ part D, i < p → rank i < rank p)
    (cap : ∀ E ∈ s, score X part rank E ≤ 2^(5*len E))
    (par : (part D ∩ Y).card % 2 = (part D ∩ X).card % 2)
    (ij : i < j)
    (same : ∀ p < i, p ∈ X ↔ p ∈ Y)
    (only : ∀ p < j, (p ∉ X ∧ p ∈ Y) ↔ p = i) :
    ∑ E ∈ s, price (score X part rank) E ≠ ∑ E ∈ s, price (score Y part rank) E := by
  have early : ∀ E ∈ s, stop E ≤ stop D → ∀ p ∈ part E, p < j := by
    intro E e small p hp
    apply after p (mem_biUnion.mpr ⟨E,e,hp⟩)
    have := buffer E e p hp
    have := lenPos E
    unfold stop at small ⊢
    omega
  have drop : score Y part rank D < score X part rank D := by
    obtain ⟨no,yes⟩ := (only i ij).mpr rfl
    refine rankDrop _ _ rank i (mem_inter.mpr ⟨atD,yes⟩)
      (fun h => no (mem_inter.mp h).2) par ?_ ?_
    · intro p hp ne
      obtain ⟨d,y⟩ := mem_inter.mp hp
      refine mem_inter.mpr ⟨d,?_⟩
      by_contra bad
      exact ne ((only p (early D here le_rfl p d)).mp ⟨bad,y⟩)
    · intro p hp out
      obtain ⟨d,x⟩ := mem_inter.mp hp
      apply ordered p d
      rcases lt_trichotomy p i with lt|eq|gt
      · exact False.elim (out (mem_inter.mpr ⟨d,(same p lt).mp x⟩))
      · exact False.elim (no (eq ▸ x))
      · exact gt
  refine noCancellation s D _ _ here cap drop ?_ ?_
  · intro E e small
    by_cases eq : E = D
    · rw [eq]
      exact drop.le
    apply sum_le_sum_of_subset
    intro p hp
    obtain ⟨d,y⟩ := mem_inter.mp hp
    refine mem_inter.mpr ⟨d,?_⟩
    by_contra bad
    obtain rfl := (only p (early E e small p d)).mp ⟨bad,y⟩
    exact eq (unique E e d)
  · intro E e l r
    have common : part E ∩ X = part E ∩ Y := by
      ext p
      rw [mem_inter,mem_inter]
      by_cases h : p ∈ part E
      · have lt := earlier l r first (buffer E e p h)
        rw [same p (before p (mem_biUnion.mpr ⟨E,e,h⟩) lt)]
      · simp [h]
    unfold score
    rw [common]

#print axioms crosses
#print axioms earlier
#print axioms distinct
#print axioms lowSum
#print axioms rankDrop
#print axioms noCancellation
#print axioms forbid
end PrescribedLoss
