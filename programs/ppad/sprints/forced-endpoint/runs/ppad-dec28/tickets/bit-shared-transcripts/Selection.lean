import Support
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic

/- Selecting comparisons after the cut and paying for a physical pair only once. -/
namespace Shared
open Finset TernarySupport
open scoped Classical

/-- Each group has b candidates on each side. Use one offset pair in every
    group, then remove only row groups of surviving bad pairs. -/
theorem chooseGroups {g b : ℕ} (hb : 0 < b)
    (E : Finset ((Fin g × Fin b) × (Fin g × Fin b))) :
    ∃ u v : Fin b, ∃ J : Finset (Fin g),
       g ≤ J.card + E.card / (b*b) ∧
       ∀ i ∈ J, ∀ j ∈ J, ((i,u),(j,v)) ∉ E := by
  let slot := fun e : (Fin g × Fin b) × (Fin g × Fin b) => (e.1.2,e.2.2)
  have bd : E.card < (univ : Finset (Fin b × Fin b)).card * (E.card / (b*b) + 1) := by
    simp only [card_univ, Fintype.card_prod, Fintype.card_fin]
    have pos : 0 < b*b := by positivity
    rw [mul_comm]
    exact (Nat.div_lt_iff_lt_mul pos).mp (Nat.lt_succ_self _)
  obtain ⟨⟨u,v⟩,_,lt⟩ := exists_card_fiber_lt_of_card_lt_mul (f := slot) bd
  let A := E.filter (fun e => slot e = (u,v))
  let bad := A.image (fun e => e.1.1)
  have cb : bad.card ≤ A.card := card_image_le
  have ca : A.card ≤ E.card / (b*b) := Nat.le_of_lt_succ lt
  refine ⟨u,v, univ \ bad, ?_, ?_⟩
  · rw [card_sdiff (subset_univ _),card_univ,Fintype.card_fin]
    omega
  · intro i hi j _ h
    exact (mem_sdiff.mp hi).2 (mem_image.mpr ⟨((i,u),(j,v)),mem_filter.mpr ⟨h,rfl⟩,rfl⟩)

#print axioms chooseGroups

abbrev K := ZMod 2
abbrev Word (n : ℕ) := Fin n → Bool
abbrev Trit (t : ℕ) := Fin t → ZMod 3
def bit (x : Bool) : K := if x then 1 else 0

variable {n t D : ℕ}
def check (m x y : Word n) : Prop :=
  ∀ i, m i = true → (∑ j ∈ univ.filter (fun j => j ≤ i), (bit (x j) + bit (y j))) = 0

/-- When inactive pairs agree, the first disagreement violates an active prefix. -/
theorem prefixTest (m x y : Word n) (fixed : ∀ i, m i = false → x i = y i) :
    check m x y ↔ x = y := by
  constructor
  · intro ok
    funext i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      cases z : m i with
      | false => exact fixed i z
      | true =>
        have eq := ok i z
        rw [sum_eq_single i] at eq
        · cases hx : x i <;> cases hy : y i <;> simp [bit,hx,hy] at eq ⊢
        · intro j hj ne
          rw [ih j (lt_of_le_of_ne (mem_filter.mp hj).2 ne)]
          cases y j <;> decide
        · simp
  · rintro rfl i _
    apply sum_eq_zero
    intro j _
    cases x j <;> decide

#print axioms prefixTest

def active (m : Word n) := univ.filter (fun i => m i = true)
def fill (m z : Word n) : Word n := fun i => m i || z i
def word (m w z : Word n) : Word n := fun i => if m i then z i else w i
def change (q : Word n → Word n → Word n → Trit t) (m w : Word n) (i : Fin t) (z : Word n) :=
  q (fill m z) (word m w z) (word m w z) i

/-- A factorization of the completed matrix is only constrained at reached entries.
    The left label A can contain any residual information in addition to the trits. -/
theorem bond {A : Type} [Fintype A]
    (q : Word n → Word n → Word n → Trit t)
    (start : ∃ m w, q m w w = 0)
    (small : ∀ m w i, Poly 2 (change q m w i))
    (left : Word n → Word n → Trit t)
    (lab : Word n → Word n → A)
    (right : Word n → A → Word n → Trit t)
    (split : ∀ m x y, q m x y = left m x + right m (lab m x) y)
    (u v : Word n → Word n → Fin D → K)
    (valid : ∀ m x y, q m x y = 0 →
      ∑ i, u m x i * v m y i = if check m x y then 1 else 0) :
    2^n ≤ 2^(4*t) * (3^t * Fintype.card A * D) := by
  let M := univ.filter (fun m => ∃ w, q m w w = 0)
  have nz : M.Nonempty := by
    obtain ⟨m,w,hw⟩ := start
    exact ⟨m,mem_filter.mpr ⟨mem_univ _, w, hw⟩⟩
  obtain ⟨m,hm,maxi⟩ := exists_max_image M (fun m => (active m).card) nz
  obtain ⟨w,hw⟩ := (mem_filter.mp hm).2
  let f := change q m w
  let S := univ.filter (fun z => ∀ i ∈ univ, f i z = 0)
  let z₀ : Word n := fun i => m i && w i
  have e₁ : fill m z₀ = m := by
    funext i
    cases h : m i <;> simp [fill,z₀,h]
  have e₂ : word m w z₀ = w := by
    funext i
    cases h : m i <;> simp [word,z₀,h]
  have support : 2^n ≤ 2^(4*t) * S.card := by
    have aux := candidates univ f (fun _ => 2) (small m w) z₀ (by
      intro i _
      simp [f,change,e₁,e₂,hw])
    simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul,
      show 2 * (t * 2) = 4*t by omega] at aux
    unfold S
    convert aux using 3
    ext z
    simp
  let data (z : S) := word m w z.val
  have good (z : S) : fill m z.val = m ∧ q m (data z) (data z) = 0 := by
    have ok : q (fill m z.val) (data z) (data z) = 0 := by
      funext i
      exact (mem_filter.mp z.property).2 i (mem_univ _)
    have big := maxi _ (mem_filter.mpr ⟨mem_univ _,data z,ok⟩)
    have sub : active m ⊆ active (fill m z.val) := by
      intro i hi
      simp [active,fill,(mem_filter.mp hi).2]
    have eq := eq_of_subset_of_card_le sub big
    have stay : fill m z.val = m := by
      funext i
      have iff : i ∈ active m ↔ i ∈ active (fill m z.val) := by rw [eq]
      simp only [active,mem_filter,mem_univ,true_and] at iff
      exact Bool.eq_iff_iff.mpr iff.symm
    rw [stay] at ok
    exact ⟨stay,ok⟩
  have inj : Function.Injective data := by
    intro z z' eq
    apply Subtype.ext
    funext i
    have e := congrFun eq i
    have a := congrFun (good z).1 i
    have b := congrFun (good z').1 i
    cases h : m i <;> simp [data,word,fill,h] at a b e ⊢
    · rw [a,b]
    · exact e
  let key (z : S) := (left m (data z),lab m (data z))
  have bound : Fintype.card S ≤ Fintype.card (Trit t × A) * D := by
    apply le_of_not_gt
    intro tooMany
    obtain ⟨a,ha⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card key tooMany
    let L := univ.filter (fun z => key z = a)
    let row (x : L) := data x.val
    let B : Matrix L (Fin D) K := Matrix.of (fun x i => u m (row x) i)
    let C : Matrix (Fin D) L K := Matrix.of (fun i y => v m (row y) i)
    have eye : B * C = 1 := by
      ext x y
      have same : key x.val = key y.val :=
        (mem_filter.mp x.property).2.trans (mem_filter.mp y.property).2.symm
      obtain ⟨l,r⟩ := Prod.mk.inj same
      have reach : q m (row x) (row y) = 0 := by
        change q m (data x.val) (data y.val) = 0
        rw [split,l,r,← split]
        exact (good y.val).2
      have agree : ∀ i, m i = false → row x i = row y i := by
        intro i hv
        simp [row,data,word,hv]
      have sep : row x = row y ↔ x = y :=
        ⟨fun h => Subtype.ext (inj h), fun h => h ▸ rfl⟩
      rw [Matrix.mul_apply,Matrix.one_apply]
      simpa only [B,C,Matrix.of_apply,prefixTest _ _ _ agree,sep] using valid _ _ _ reach
    have rank := (Matrix.rank_mul_le_left B C).trans B.rank_le_card_width
    rw [eye,Matrix.rank_one,Fintype.card_fin,Fintype.card_coe] at rank
    exact (not_le.mpr ha) rank
  simp only [Fintype.card_coe,Fintype.card_prod,Trit,Fintype.card_fun,
    Fintype.card_fin,ZMod.card] at bound
  exact support.trans (Nat.mul_le_mul_left _ bound)

#print axioms bond
end Shared
