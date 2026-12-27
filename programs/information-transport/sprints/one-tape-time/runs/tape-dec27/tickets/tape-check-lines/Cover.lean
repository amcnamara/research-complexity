import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- One physical chunk is indexed by the slot (a,s) and the offset row v.
   Its line label is (a,v+s). No independence of the chunks is assumed. -/
namespace LineReview
open Finset
variable {F : Type} [Field F] [Fintype F] [DecidableEq F]

def line (k : F × F) : Finset (F × F) := univ.image fun y => (k.2 + k.1 * y, y)
def label (i : F × F × F) : F × F := (i.1, i.2.2 + i.2.1)

theorem length (k : F × F) : (line k).card = Fintype.card F := by
  unfold line
  rw [card_image_of_injective,card_univ]
  intro x y eq
  exact congrArg Prod.snd eq

theorem onLine {p k : F × F} (mem : p ∈ line k) : p.1 = k.2 + k.1 * p.2 := by
  obtain ⟨y,_,rfl⟩ := mem_image.mp mem
  rfl

theorem intersection {k j : F × F} (diff : k ≠ j) : (line k ∩ line j).card ≤ 1 := by
  refine card_le_one.mpr ?_
  intro x hx y hy
  have xk := onLine (mem_inter.mp hx).1
  have xj := onLine (mem_inter.mp hx).2
  have yk := onLine (mem_inter.mp hy).1
  have yj := onLine (mem_inter.mp hy).2
  have slopes : k.1 ≠ j.1 := by
    intro eq
    rw [eq] at xk
    exact diff (Prod.ext eq (add_right_cancel (xk.symm.trans xj)))
  have prod : (k.1-j.1)*x.2 = (k.1-j.1)*y.2 := by
    rw [sub_mul, sub_mul]
    have eq : k.1*x.2 - k.1*y.2 = j.1*x.2 - j.1*y.2 := by
      calc
        _ = x.1-y.1 := by rw [xk,yk,add_sub_add_left_eq_sub]
        _ = _ := by rw [xj,yj,add_sub_add_left_eq_sub]
    apply sub_eq_zero.mp
    rw [sub_sub_sub_comm, eq, sub_self]
  have yy := mul_left_cancel₀ (sub_ne_zero.mpr slopes) prod
  exact Prod.ext (by rw [xk,yk,yy]) yy

theorem spread (p : ℕ) (q : Fintype.card F = 2*p) (A : Finset (F × F))
    (few : A.card ≤ p) : A.card * p ≤ (A.biUnion line).card := by
  induction A using Finset.induction_on with
  | empty => simp
  | @insert k A hk ih =>
    rw [card_insert_of_not_mem hk] at few ⊢
    have prev := ih (by omega)
    have shared : (line k ∩ A.biUnion line).card ≤ A.card := by
      rw [inter_biUnion]
      refine card_biUnion_le.trans ?_
      have bound : ∀ j ∈ A, (line k ∩ line j).card ≤ 1 := by
        intro j hj
        exact intersection (fun eq => hk (eq.symm ▸ hj))
      simpa using sum_le_sum bound
    have add := card_union_add_card_inter (line k) (A.biUnion line)
    rw [length, q] at add
    rw [biUnion_insert, Nat.succ_mul]
    omega

theorem multiplicity (C : Finset (F × F × F)) :
    C.card ≤ (C.image label).card * Fintype.card F := by
  let encode (i : F × F × F) := (label i, i.2.1)
  have inj : Function.Injective encode := by
    rintro ⟨a,s,v⟩ ⟨b,t,w⟩ eq
    simp only [encode,label,Prod.mk.injEq] at eq
    obtain ⟨⟨rfl,eq⟩,rfl⟩ := eq
    rw [add_right_cancel eq]
  rw [← card_univ, ← card_product]
  exact card_le_card_of_injOn encode
    (fun i hi => mem_product.mpr ⟨mem_image_of_mem label hi,mem_univ _⟩) inj.injOn

/-- Any adaptively selected physical chunks of total count at least q²/2.
    The length condition permits either parity of log m. -/
theorem cover (p m : ℕ) (q : Fintype.card F = 2*p)
    (size : m ≤ 2 * (Fintype.card F)^2)
    (C : Finset (F × F × F)) (many : (Fintype.card F)^2 ≤ 2*C.card) :
    m ≤ 8 * ((C.image label).biUnion line).card := by
  have enough : p ≤ (C.image label).card := by
    apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := F))
    have upper := multiplicity C
    rw [q] at upper many ⊢
    linarith only [upper, many]
  obtain ⟨A,sub,ha⟩ := exists_subset_card_eq enough
  have lower := (spread p q A ha.le).trans
    (card_le_card (biUnion_subset_biUnion_of_subset_left line sub))
  rw [ha] at lower
  rw [q] at size
  linarith only [lower,size]
end LineReview

#print axioms LineReview.intersection
#print axioms LineReview.cover

/- Numerical test for the separate proof using few short records.
   V is a finite family of groups. F covers the per-visit metadata.
   Snapshots are accounted for separately when encoding a short group. -/
namespace LineReview
open Finset
theorem manyShort {α : Type} (V : Finset α) (visits : α → ℕ) (q K m F C : ℕ)
    (qp : 1024 ≤ q) (kp : 0 < K) (mp : 0 < m) (fp : 0 < F)
    (tail : m ≤ 4*K) (tiny : 2048*F ≤ m)
    (cross : 2048*F*C ≤ q*m)
    (pack : 2*q*K ≤ C + 2*K*V.card + K)
    (budget : ∑ i ∈ V, visits i ≤ C + V.card + 1) :
    193 ≤ (V.filter (fun i => 128*F*visits i ≤ m)).card := by
  have useC : 2*C ≤ q*K := by
    linarith only [cross,Nat.mul_le_mul_right C fp,Nat.mul_le_mul_left q tail,Nat.zero_le C]
  have rise : q ≤ 2*V.card := by
    apply Nat.le_of_mul_le_mul_right _ kp
    linarith only [pack, useC, Nat.mul_le_mul_right K qp, kp]
  have useV : 512*F*(∑ i ∈ V, visits i) ≤ V.card*m := by
    have av := Nat.mul_le_mul_right m rise
    have cg : 1 ≤ V.card := by omega
    linarith only [Nat.mul_le_mul_left (512*F) budget,cross,av,
      Nat.mul_le_mul_left V.card tiny, Nat.mul_le_mul_right F cg]
  let good (i : α) := 128*F*visits i ≤ m
  have rate (i : α) (_ : i ∈ V) :
      m ≤ 128*F*visits i + (if good i then 1 else 0)*m := by
    unfold good
    split <;> simp
    omega
  have s := sum_le_sum rate
  simp only [sum_const,nsmul_eq_mul,Nat.cast_id,sum_add_distrib,← mul_sum,← sum_mul] at s
  rw [← card_filter] at s
  change 193 ≤ (V.filter good).card
  apply Nat.le_of_mul_le_mul_right _ mp
  linarith only [s, useV, Nat.mul_le_mul_right m (show 512 ≤ V.card by omega),mp]
end LineReview

#print axioms LineReview.manyShort
