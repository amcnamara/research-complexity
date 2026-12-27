import Partial
import Changes
import RowTail

/-!
The deterministic part of the probability bound. The transition relation
can depend on the entire schedule, fixed before the input. The counted
exception consists of fast seeds with no high-density nearby subcube.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {N T L b k n P K d H C B : ℕ} {S Q : Type} {x : Word N}
    {a : Adaptive.Path Q} {M : Machine Q} {o : Fin b}

def charge (n k d : ℕ) (o : Fin b) (a : Adaptive.Path Q) (z : Color T N) :=
  fee (3*(3*n)+d) (part T N (paint T N k o a) a z).card (cost (3*n) k o a z)

theorem encodeMask (r : Full M x T a) (hn : 0 < n) (u : Finset (Color T N))
    (price : ∑ z ∈ u, charge n k d o a z ≤ C) :
    u.biUnion (part T N (paint T N k o a) a) ∈ library N (C/(15*n)) := by
  let c := paint T N k o a
  let J := part T N c a
  let v := u.filter fun z => (J z).card ≠ 0
  have eq : u.biUnion J = v.biUnion J := by
    ext i
    constructor
    · intro hi
      obtain ⟨z,hz,h⟩ := mem_biUnion.mp hi
      exact mem_biUnion.mpr ⟨z,mem_filter.mpr ⟨hz,(card_pos.mpr ⟨i,h⟩).ne'⟩,h⟩
    · intro hi
      obtain ⟨z,hz,h⟩ := mem_biUnion.mp hi
      exact mem_biUnion.mpr ⟨z,(mem_filter.mp hz).1,h⟩
  rw [eq]
  refine mem_filter.mpr ⟨mem_univ _,(Nat.le_div_iff_mul_le (by omega)).mpr ?_⟩
  apply (Nat.mul_le_mul_right _ (changePrice r c v)).trans
  rw [sum_mul]
  apply le_trans _ price
  apply le_trans _ (sum_le_sum_of_subset (show v ⊆ u from filter_subset _ _))
  apply sum_le_sum
  intro z hz
  have ne : (J z).card ≠ 0 := (mem_filter.mp hz).2
  change (ports k o a z).card * (15*n) ≤ fee _ (J z).card (cost (3*n) k o a z)
  rw [fee,if_neg ne,cost, Nat.mul_comm _ (15*n), show 5*(3*n) = 15*n by ring]
  omega

def near (x : Word N) (A Y : Finset (Word N)) (n C : ℕ) :=
  ∃ J ∈ library N (C/(15*n)), rich x A Y C J

variable [Fintype Q] [Fintype S] {X : S → Word N} {A Y : Finset (Word N)}

theorem rowMass (width : Width Q (L+N) N b (3*n)) (hb : 0 < b) (hk : 0 < k)
    (yes : Y.card ≤ 2^H) (posP : 0 < P) (pn : P ≤ n) (cap : 2*k ≤ K*P)
    (sp : rowSpread X P K (Fintype.card S))
    (costBound : loss (L+N) N b k (3*n) d ≤ B) (fit : B + H < N)
    (paths : ∀ y, y ∈ A → fast M L y) (closed : ∀ y, accepts M y → y ∈ A) :
    #{s | X s ∈ A ∧ ¬near (X s) A Y n (allowance N B H k)} * 2^d ≤ Fintype.card S := by
  let E := univ.filter fun s => X s ∈ A ∧ ¬near (X s) A Y n (allowance N B H k)
  let W := 3*n
  let T := L+N
  let F := fun s : ↥E => X s.val
  have sub : rowSpread F P K (Fintype.card S) := by
    intro J hj y
    apply le_trans _ (sp J hj y)
    apply Nat.mul_le_mul_right
    apply card_le_card_of_injOn Subtype.val
    · exact fun _ h => mem_filter.mpr ⟨mem_univ _,(mem_filter.mp h).2⟩
    exact fun _ _ _ _ h => Subtype.ext h
  have full (s : ↥E) := padded (paths (F s) (mem_filter.mp s.property).2.1)
  choose run r using full
  choose off offBound using fun s => offset hb (r s).1
  let c := fun s => paint T N k (off s) (run s)
  let J := fun z s => part T N (c s) (run s) z
  let f := fun (z : Color T N) s => (cost W k (off s) (run s) z,serial k (off s) (F s) (run s) z)
  have over : Fintype.card (Color T N) * N * 2^d ≤ 2^(3*W+d) := by
    rw [pow_add]
    apply Nat.mul_le_mul_right
    simp only [Color,Region,Fintype.card_prod,Fintype.card_fin]
    have input : N ≤ 2^W := le_trans (Nat.le_succ N) width.input
    apply (Nat.mul_le_mul (Nat.mul_le_mul width.time width.input) input).trans
    simp only [← pow_add,W]
    exact le_of_eq (by congr 1; omega)
  apply le_of_not_gt
  intro tooMany
  have many : Fintype.card S < Fintype.card ↥E * 2^d := by
    rw [Fintype.card_coe]
    exact tooMany
  obtain ⟨s,good⟩ := choose_good F f J
    (fun z t cheap => sub _ (cheapRows (r t) (off t) z posP pn hk cap cheap))
    (fun z _ => serial_bound width z) over many
  have agree : ∀ z t v, f z v = f z t →
      Match T z (c t) (c v) (F t) (F v) (run t) (run v) :=
    fun _ t v h => serial_sound (r t).1 (r v).1 (congrArg Prod.snd h.symm)
  let p : Color T N → ℕ := charge n k d (off s) (run s)
  have bound : ∑ z, p z ≤ B := (total_cost (r s) hk (offBound s)).trans costBound
  obtain ⟨u,price,high⟩ := selectMask r
    (fun y _ path => closed y (original path.1)) agree s p yes bound fit
    (fun z => narrow (off s) hk (r s).1 z) good
  exact (mem_filter.mp s.property).2.2
    ⟨_,encodeMask (r s) (posP.trans_le pn) u price,high⟩

end
end Transport

#print axioms Transport.encodeMask
#print axioms Transport.rowMass
