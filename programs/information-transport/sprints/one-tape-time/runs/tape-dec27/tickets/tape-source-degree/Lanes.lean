import Projection
import Price

/-!
Lift independent sets to arbitrary lane patterns. For any additive
source the uniform law on distinct words is flat on a free subset.
-/
namespace DegreeVolume
open Adaptive DegreeRows Finset
open scoped Classical
noncomputable section
variable {N n d m k : ℕ} {A : Finset (Word N)}

def point (A : Finset (Word N)) (x : ↥A) : Word N := x.val

theorem flat {I : Finset (Fin N)}
    (closed : ∀ x ∈ A, ∀ y ∈ A, (fun i => x i ^^ y i) ∈ A)
    (free : freeOn (fun v => v ∈ A) I) :
    Marginal (point A) (Fintype.card ↥A) I := by
  intro w
  let U := univ.filter (fun x : ↥A => mask I (point A x) = w)
  have shifts (v : ↥I → Bool) : ∃ y : ↥A, ∀ j : ↥I, y.val j.val = v j := by
    obtain ⟨y,hy,h⟩ := free (fun i => if hi : i ∈ I then v ⟨i,hi⟩ else false)
    exact ⟨⟨y,hy⟩,fun j => by simpa only [dif_pos j.property] using h j.val j.property⟩
  choose shift pattern using shifts
  let inject (z : ↥U × (↥I → Bool)) : ↥A :=
    ⟨fun i => z.1.val.val i ^^ (shift z.2).val i,
      closed _ z.1.val.property _ (shift z.2).property⟩
  have common (x : ↥U) (j : ↥I) : x.val.val j.val = w j.val := by
    have h := congrFun (mem_filter.mp x.property).2 j.val
    simpa only [mask,point,if_pos j.property] using h
  have inj : Function.Injective inject := by
    rintro ⟨x,v⟩ ⟨y,u⟩ eq
    have atBit (i : Fin N) : (x.val.val i ^^ (shift v).val i) =
        (y.val.val i ^^ (shift u).val i) :=
      congrFun (congrArg Subtype.val eq) i
    have same : v = u := by
      funext j
      simpa only [common x j,common y j,pattern,Bool.xor_right_inj] using atBit j.val
    subst u
    exact Prod.ext (Subtype.ext (Subtype.ext (funext fun i =>
      Bool.xor_left_inj.mp (atBit i)))) rfl
  simpa only [Fintype.card_prod,Fintype.card_fun,Fintype.card_bool,Fintype.card_coe,U] using
    Fintype.card_le_of_injective inject inj

def lane (hn : 0 < n) (i : Fin N) : Fin n := ⟨i.val%n,Nat.mod_lt _ hn⟩

theorem laneDensity (hn : 0 < n) (fit : m ≤ d)
    (x : Fin N → Fin d → Bool)
    (address : ∀ i j, x i = x j → i.val/n = j.val/n)
    (C : ℕ → Word N → Prop) (constants : ∀ l b, C l (fun _ => b))
    (gate : labels x C)
    (closed : ∀ y ∈ A, ∀ z ∈ A, (fun i => y i ^^ z i) ∈ A)
    (assemble : ∀ g : Fin n → Word N, (∀ l, C k (g l)) →
      (fun i => g (lane hn i) i) ∈ A) :
    density (point A) (Fintype.card ↥A) n (2^m) (dim m k) := by
  intro J cap
  let L (l : Fin n) := J.filter fun i => lane hn i = l
  have unique (l : Fin n) : Set.InjOn (fun i : Fin N => i.val/n) ↑(L l) := by
    intro i hi j hj h
    have eql : lane hn i = lane hn j :=
      (mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm
    have e : i.val%n = j.val%n := congrArg Fin.val eql
    change i.val/n = j.val/n at h
    apply Fin.ext
    have eq := Nat.div_add_mod i.val n
    rw [h,e,Nat.div_add_mod] at eq
    exact eq.symm
  have lc (l : Fin n) : (L l).card ≤ 2^m := by
    apply le_trans _ cap
    exact card_le_card_of_injOn _ (fun _ hi => mem_image_of_mem _ (mem_filter.mp hi).1)
      (unique l)
  have inj (l : Fin n) : Set.InjOn x ↑(L l) :=
    fun i hi j hj eq => unique l hi hj (address i j eq)
  choose I sub rate free using
    fun l => prescribed (k := k) C constants x gate (L l) (inj l) fit (lc l)
  have held (i : Fin N) (l : Fin n) (h : i ∈ I l) : i ∈ J ∧ lane hn i = l :=
    mem_filter.mp (sub l h)
  have separate : (↑(univ : Finset (Fin n)) : Set (Fin n)).PairwiseDisjoint I := by
    apply pairwiseDisjoint_iff.mpr
    rintro l _ t _ ⟨i,hi⟩
    obtain ⟨il,it⟩ := mem_inter.mp hi
    exact (held i l il).2.symm.trans (held i t it).2
  refine ⟨univ.biUnion I,?_,?_,flat closed ?_⟩
  · intro i hi
    obtain ⟨l,_,il⟩ := mem_biUnion.mp hi
    exact (held i _ il).1
  · have total : ∑ l, (L l).card = J.card := by
      simpa [L] using sum_card_fiberwise_eq_card_filter J univ (lane hn)
    rw [card_biUnion separate,← total,mul_sum,mul_sum]
    exact sum_le_sum fun l _ => rate l
  intro y
  choose g ok values using fun l => free l y
  refine ⟨_,assemble g ok,?_⟩
  intro i hi
  obtain ⟨l,_,il⟩ := mem_biUnion.mp hi
  rw [(held i l il).2]
  exact values l _ il

end
end DegreeVolume
#print axioms DegreeVolume.flat
#print axioms DegreeVolume.laneDensity
