import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

/-!
Double count incidences of sites and mixed boards. A board index is a
bit per internal edge and one slot used for both the switch and the supply.
All sets here are finite, including the output names at each board.
-/
namespace CorrectionArea
open Finset
open scoped Classical
noncomputable section

variable {E J I V A : Type}

def matchBits [Fintype E] (U : Finset E) (target : E → Bool) :=
  univ.filter (fun f : E → Bool => ∀ x ∈ U, f x = target x)

theorem match_bound [Fintype E] (U : Finset E) (target : E → Bool) :
    Fintype.card (E → Bool) ≤ (matchBits U target).card * 2 ^ U.card := by
  let save (f : E → Bool) : (E → Bool) × (U → Bool) :=
    (fun x => if x ∈ U then target x else f x, fun y => f y)
  have hit : ∀ f ∈ (univ : Finset (E → Bool)),
      save f ∈ (matchBits U target) ×ˢ (univ : Finset (U → Bool)) := by
    intro f _
    exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_univ _, fun x hx => if_pos hx⟩, mem_univ _⟩
  have inj : Function.Injective save := by
    intro f g h
    funext x
    by_cases hx : x ∈ U
    · exact congrFun (congrArg Prod.snd h) ⟨x, hx⟩
    · simpa only [save, if_neg hx] using congrFun (congrArg Prod.fst h) x
  have t := card_le_card_of_injOn save hit inj.injOn
  rw [card_univ, card_product, card_univ, Fintype.card_fun (α := ↥U), Fintype.card_bool,
      Fintype.card_coe] at t
  exact t

abbrev Board (E J : Type) := (E → Bool) × J

def keep [Fintype E] [Fintype J] (U : Finset E) (target : E → Bool) (ban : Finset J) :=
  matchBits U target ×ˢ (univ \ ban)

theorem keep_bound [Fintype E] [Fintype J] {p : ℕ}
    (U : Finset E) (target : E → Bool) (ban : Finset J)
    (hu : U.card ≤ 4*p) (hj : 2*ban.card ≤ Fintype.card J) :
    Fintype.card (Board E J) ≤ (keep U target ban).card * 2 ^ (4*p+1) := by
  have left : Fintype.card (E → Bool) ≤ (matchBits U target).card * 2 ^ (4*p) :=
    (match_bound U target).trans (Nat.mul_le_mul_left _
      (Nat.pow_le_pow_right (by decide : 0 < 2) hu))
  have right : Fintype.card J ≤ (univ \ ban).card * 2 := by
    rw [card_sdiff (subset_univ _), card_univ]
    omega
  unfold Board
  rw [Fintype.card_prod, keep, card_product, pow_succ]
  exact (Nat.mul_le_mul left right).trans_eq (by ring)

-- A single corrected name can serve several controls, but their disjoint
-- regions all have to occur in its one deterministic transcript.
theorem load_bound {p e : ℕ} (sites : Finset I) (bad : Finset A)
    (reads : A → Finset V) (owner : V → Option I)
    (cap : bad.card ≤ e) (budget : ∀ a ∈ bad, (reads a).card ≤ p)
    (hit : ∀ i ∈ sites, ∃ a ∈ bad, ∃ x ∈ reads a, owner x = some i) :
    sites.card ≤ e * p := by
  have inside : sites.image some ⊆ bad.biUnion (fun a => (reads a).image owner) := by
    intro i hi
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
    obtain ⟨a, ha, x, hx, h⟩ := hit j hj
    exact mem_biUnion.mpr ⟨a, ha, mem_image.mpr ⟨x, hx, h⟩⟩
  calc
    sites.card = (sites.image some).card := (card_image_of_injective sites (f := some) (fun _ _ h => Option.some.inj h)).symm
    _ ≤ _ := card_le_card inside
    _ ≤ ∑ a ∈ bad, ((reads a).image owner).card := card_biUnion_le
    _ ≤ ∑ _a ∈ bad, p := sum_le_sum fun a ha => card_image_le.trans (budget a ha)
    _ = bad.card * p := by simp
    _ ≤ e * p := Nat.mul_le_mul_right _ cap

theorem area [Fintype I] [Fintype E] [Fintype J] [Nonempty J] {p e : ℕ}
    (U : I → Finset E) (target : I → E → Bool) (ban : I → Finset J)
    (bad : Board E J → Finset A) (reads : Board E J → A → Finset V)
    (owner : V → Option I)
    (hu : ∀ i, (U i).card ≤ 4*p)
    (hj : ∀ i, 2*(ban i).card ≤ Fintype.card J)
    (cap : ∀ b, (bad b).card ≤ e)
    (budget : ∀ b, ∀ a ∈ bad b, (reads b a).card ≤ p)
    (hit : ∀ i, ∀ b ∈ keep (U i) (target i) (ban i),
        ∃ a ∈ bad b, ∃ x ∈ reads b a, owner x = some i) :
    Fintype.card I ≤ e * p * 2 ^ (4*p+1) := by
  let good i := keep (U i) (target i) (ban i)
  let sites (b : Board E J) := univ.filter (fun i => b ∈ good i)
  have loads : ∀ b, (sites b).card ≤ e*p := by
    intro b
    apply load_bound _ _ (reads b) owner (cap b) (budget b)
    exact fun i h => hit i b (mem_filter.mp h).2
  have swap : (∑ i, (good i).card) = ∑ b, (sites b).card := by
    calc
      _ = ∑ i, ∑ b, if b ∈ good i then 1 else (0 : ℕ) := by simp [sum_boole]
      _ = ∑ b, ∑ i, if b ∈ good i then 1 else (0 : ℕ) := sum_comm
      _ = _ := by simp [sum_boole, sites]
  apply Nat.le_of_mul_le_mul_left _ (Fintype.card_pos (α := Board E J))
  calc
    _ = ∑ _i : I, Fintype.card (Board E J) := by simp [mul_comm]
    _ ≤ ∑ i, (good i).card * 2 ^ (4*p+1) :=
      sum_le_sum fun i _ => keep_bound _ _ _ (hu i) (hj i)
    _ = (∑ b, (sites b).card) * 2 ^ (4*p+1) := by rw [← sum_mul, swap]
    _ ≤ (∑ _b : Board E J, e*p) * 2 ^ (4*p+1) :=
      Nat.mul_le_mul_right _ (sum_le_sum fun b _ => loads b)
    _ = _ := by simp [mul_assoc]

#print axioms area
#print axioms match_bound
#print axioms keep_bound
#print axioms load_bound

end
end CorrectionArea
