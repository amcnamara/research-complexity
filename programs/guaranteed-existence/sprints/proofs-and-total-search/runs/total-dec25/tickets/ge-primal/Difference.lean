import Sharing

namespace Sharing
open Finset
variable {V : Type*} [DecidableEq V] {U A R S : Finset V} {x : V}

def delta (t : Comparison V) (S : Finset V) (x : V) :=
  miss t (insert x S) - miss t S

/-- The inserted label belongs to the left block of the larger instance. -/
theorem deltaSplit (t : Comparison V) (h : Disjoint A R) (ha : x ∉ A) (hr : x ∉ R) :
    delta t (A ∪ R) x =
      wins t (insert x A) x * delta t R x -
      (∑ i ∈ A, wins t A i * (t.edge x i * delta t R i)) +
      ∑ j ∈ R, wins t R j * delta t (insert j A) x := by
  have left : (∑ i ∈ A, wins t (insert x A) i * delta t R i) =
      (∑ i ∈ A, wins t A i * delta t R i) -
      (∑ i ∈ A, wins t A i * (t.edge x i * delta t R i)) := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro i hi
    rw [withVertex t ha, t.flip (show i ≠ x from fun e => ha (e ▸ hi))]
    ring
  have right : (∑ j ∈ R, wins t R j * delta t (insert j A) x) =
      (∑ j ∈ R, wins t R j * miss t (insert j (insert x A))) -
      ∑ j ∈ R, wins t R j * miss t (insert j A) := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl ?_
    intro j _
    rw [delta, insert_comm x j, mul_sub]
  rw [right, delta, ← insert_union, split t (disjoint_insert_left.mpr ⟨hr,h⟩),
    split t h, sum_insert ha]
  unfold delta at left ⊢
  rw [left]
  ring

/-- Signed occurrences for the difference, indexed by size after insertion. -/
def dc (n : ℕ) : ℕ :=
  if n ≤ 3 then 2 else
  let b := n / 2
  let a := n - b
  a * dc (b+1) + b * dc (a+1)
termination_by n
decreasing_by all_goals omega

def hc (n : ℕ) : ℕ :=
  if n ≤ 2 then 0 else if n = 3 then 2 else
  let b := n / 2
  let a := n - b
  hc b + a * dc (b+1) + b * hc (a+1)
termination_by n
decreasing_by all_goals omega

theorem payDelta (n : ℕ) (hn : 3 ≤ n) (hS : S ⊆ U) (hcS : S.card + 1 = n)
    (hx : x ∈ U) (hxs : x ∉ S) :
    Expansion U (dc n) n (fun t => delta t S x) := by
  induction n using Nat.strong_induction_on generalizing S x with
  | h n ih =>
    rw [dc]
    split_ifs with hsmall
    · have he : n = 3 := by omega
      rw [he] at hcS ⊢
      obtain ⟨i,j,hij,rfl⟩ := card_eq_two.mp (show S.card = 2 by omega)
      have ha := payThree (insert_subset hx hS)
        (by rw [card_insert_of_not_mem hxs]; exact hcS)
      simp only [delta, pair _ hij, sub_zero]
      exact ha
    · obtain ⟨R, hrs, hrc⟩ := exists_subset_card_eq (show n / 2 ≤ S.card by omega)
      let A := S \ R
      have hcA : A.card = S.card - R.card := card_sdiff hrs
      have hau : A ⊆ U := (sdiff_subset : S \ R ⊆ S).trans hS
      have hru : R ⊆ U := hrs.trans hS
      have hd : Disjoint A R := sdiff_disjoint
      have hxa : x ∉ A := fun h => hxs (sdiff_subset h)
      have hxr : x ∉ R := fun h => hxs (hrs h)
      have eq : (fun t => delta t S x) = (fun t =>
          wins t (insert x A) x * delta t R x -
          (∑ i ∈ A, wins t A i * (t.edge x i * delta t R i)) +
          ∑ j ∈ R, wins t R j * delta t (insert j A) x) := by
        funext t
        simpa only [show A ∪ R = S from sdiff_union_of_subset hrs] using
          deltaSplit t hd hxa hxr
      have aux : ∀ i ∈ U, i ∉ R →
          Expansion U (dc (R.card+1)) (R.card+1) (fun t => delta t R i) :=
        fun _ hi hir => ih (R.card+1) (by omega) (by omega) hru rfl hi hir
      have top := Expansion.localStar (insert_subset hx hau) (mem_insert_self x A)
        (aux x hx hxr)
      have mid := Expansion.sum A (fun i t => wins t A i * (t.edge x i * delta t R i))
        (fun i hi => Expansion.localStar hau hi (.edge hx (hau hi)
          (fun e => hxa (e.symm ▸ hi)) (aux i (hau hi) (disjoint_left.mp hd hi))))
      have last := Expansion.sum R (fun j t => wins t R j * delta t (insert j A) x)
        (fun j hj => Expansion.localStar hru hj
          (ih (A.card + 1 + 1) (by omega) (by omega) (insert_subset (hru hj) hau)
            (by rw [card_insert_of_not_mem (disjoint_left.mp hd.symm hj)])
            hx (by simp [hxa, show x ≠ j from fun e => hxr (e.symm ▸ hj)])))
      rw [card_insert_of_not_mem hxa, show R.card + 1 + (A.card+1-1) = n by omega] at top
      rw [show R.card+1+1+(A.card-1) = n by omega] at mid
      rw [show A.card+1+1+(R.card-1) = n by omega] at last
      have p := Expansion.add (.sub top mid) last
      rw [← one_add_mul, show 1 + A.card = n - n / 2 by omega,
        show A.card+1+1 = n - n / 2 + 1 by omega, hrc] at p
      rw [eq]
      exact p

theorem newMiss (n : ℕ) (hn : 2 ≤ n) (hS : S ⊆ U) (hcS : S.card = n) :
    Expansion U (hc n) n (fun t => miss t S) := by
  induction n using Nat.strong_induction_on generalizing S with
  | h n ih =>
    rw [hc]
    split_ifs with htwo hthree
    · obtain ⟨i,j,hij,rfl⟩ := card_eq_two.mp (show S.card = 2 by omega)
      simp only [pair _ hij]
      exact .zero _
    · rw [hthree] at hcS ⊢
      exact payThree hS hcS
    · obtain ⟨R, hrs, hrc⟩ := exists_subset_card_eq (show n / 2 ≤ S.card by omega)
      let B := S \ R
      have hb : B.card = n - n / 2 := by rw [show B = S \ R from rfl, card_sdiff hrs, hcS, hrc]
      have hbu : B ⊆ U := (sdiff_subset : S \ R ⊆ S).trans hS
      have hru : R ⊆ U := hrs.trans hS
      have hd : Disjoint B R := sdiff_disjoint
      have e : (fun t => miss t S) = (fun t => miss t R +
          (∑ i ∈ B, wins t B i * delta t R i) +
          ∑ j ∈ R, wins t R j * miss t (insert j B)) := by
        funext t
        simpa only [delta, show B ∪ R = S from sdiff_union_of_subset hrs] using split t hd
      have left := Expansion.sum B (fun i t => wins t B i * delta t R i)
        (fun i hi => Expansion.localStar hbu hi (payDelta (R.card+1) (by omega) hru
          rfl (hbu hi) (disjoint_left.mp hd hi)))
      have right := Expansion.sum R (fun j t => wins t R j * miss t (insert j B))
        (fun j hj => Expansion.localStar hru hj (ih (B.card+1) (by omega) (by omega)
          (insert_subset (hru hj) hbu) (card_insert_of_not_mem (disjoint_left.mp hd.symm hj))))
      rw [show R.card + 1 + (B.card - 1) = n by omega] at left
      rw [show B.card + 1 + (R.card - 1) = n by omega] at right
      have p := Expansion.add (.add (.raise (show R.card ≤ n by omega)
        (ih R.card (by omega) (by omega) hru rfl)) left) right
      rw [hb, hrc] at p
      rw [e]
      exact p

theorem improved (U : Finset V) (hu : 2 ≤ U.card) :
    Expansion U (hc U.card + U.card) U.card (fun _ => 1) := by
  have p := newMiss _ hu (Subset.refl U) rfl
  have q := Expansion.sum U (fun i t => wins t U i)
    (fun _ hi => Expansion.raise (Nat.sub_le _ 1) (Expansion.star hi))
  simpa only [miss, sub_add_cancel, Nat.mul_one] using Expansion.add p q

#print axioms deltaSplit
#print axioms payDelta
#print axioms improved

/-- A uniform bound up to n = 2^k + 2. -/
def cap : ℕ → ℕ
  | 0 => 2
  | k+1 => (2^(k+1) + 3) * cap k

theorem two_le_cap (k : ℕ) : 2 ≤ cap k := by
  induction k with
  | zero => exact le_rfl
  | succ k ih =>
    rw [cap]
    exact ih.trans (Nat.le_mul_of_pos_left _ (Nat.succ_pos _))

theorem capCounts (k n : ℕ) (h : n ≤ 2^k + 2) : hc n ≤ cap k ∧ dc n ≤ cap k := by
  induction k generalizing n with
  | zero =>
    have hn : n ≤ 3 := h
    rw [hc, dc, cap]
    split_ifs <;> omega
  | succ k ih =>
    by_cases hn : n ≤ 3
    · have e := two_le_cap (k+1)
      rw [hc, dc]
      split_ifs <;> omega
    have h' := h
    rw [pow_succ] at h'
    let b := n / 2
    let a := n - b
    have v := ih b (by unfold b; omega)
    have w := ih (b+1) (by unfold b; omega)
    have z := ih (a+1) (by unfold a b; omega)
    have eq : a + b = n := by unfold a b; omega
    have u : (1+a+b) * cap k ≤ cap (k+1) := by
      rw [cap]
      exact Nat.mul_le_mul_right _ (by omega)
    have f : (a+b) * cap k ≤ cap (k+1) := by
      rw [cap]
      exact Nat.mul_le_mul_right _ (by omega)
    constructor
    · rw [hc, if_neg (by omega), if_neg (by omega)]
      refine le_trans ?_ u
      rw [add_mul, add_mul, one_mul]
      exact Nat.add_le_add (Nat.add_le_add v.1 (Nat.mul_le_mul_left a w.2))
        (Nat.mul_le_mul_left b z.1)
    · rw [dc, if_neg hn]
      refine le_trans ?_ f
      rw [add_mul]
      exact Nat.add_le_add (Nat.mul_le_mul_left a w.2) (Nat.mul_le_mul_left b z.2)

def triangular : ℕ → ℕ
  | 0 => 0
  | k+1 => triangular k + (k+1)

theorem twiceTriangular (k : ℕ) : 2 * triangular k = k * (k+1) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [triangular, mul_add, ih]
    ring

lemma factor (p : ℕ) (hp : 3 ≤ p) : (p*2+3)*(p-3) ≤ (p*2-3)*p := by
  have h : (p*2+3)*(p-3) + 9 = (p*2-3)*p := by
    obtain ⟨q,rfl⟩ := Nat.exists_eq_add_of_le hp
    rw [show 3+q-3 = q by omega, show (3+q)*2-3 = 3+q*2 by omega]
    ring
  omega

lemma capAux (k : ℕ) :
    cap (k+2) ≤ (2^(k+2)-3) * 2^(triangular (k+1)+6) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hp : 3 ≤ (2:ℕ)^(k+2) := by
      have h : 0 < (2:ℕ)^k := Nat.pow_pos (by decide)
      rw [pow_add]
      norm_num
      omega
    rw [cap, pow_succ 2 (k+2), triangular]
    refine le_trans (Nat.mul_le_mul_left _ ih) ?_
    rw [← mul_assoc, show triangular (k+1)+(k+1+1)+6 =
      (k+2)+(triangular (k+1)+6) by omega, pow_add 2 (k+2) (triangular (k+1)+6), ← mul_assoc]
    exact Nat.mul_le_mul_right _ (factor _ hp)

theorem capBound (k : ℕ) : cap k ≤ 2^(triangular k + 6) := by
  match k with
  | 0 => decide
  | 1 => decide
  | k+2 =>
    refine le_trans (capAux k) ?_
    rw [show triangular (k+2) = triangular (k+1)+(k+2) by rfl,
        show triangular (k+1)+(k+2)+6 =
      (k+2)+(triangular (k+1)+6) by omega, pow_add 2 (k+2) (triangular (k+1)+6)]
    exact Nat.mul_le_mul_right _ (Nat.sub_le _ _)

theorem dyadic (U : Finset V) (hu : 2 ≤ U.card) (k : ℕ) (h : U.card ≤ 2^k+2) :
    ∃ m ≤ 2^(triangular k + 6) + U.card, Expansion U m U.card (fun _ => 1) :=
  ⟨hc U.card + U.card, Nat.add_le_add_right
    ((capCounts k U.card h).1.trans (capBound k)) _, improved U hu⟩

#print axioms twiceTriangular
#print axioms dyadic
end Sharing
