import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod

/-!
Two checks of the common cut proof. Each undirected edge has a pair
of distinct darts, even when both end at the same vertex.
-/

namespace MenuCheck
open Finset
variable {E V : Type*}

abbrev Dart (E : Type*) := E × Bool

def rev (d : Dart E) : Dart E := (d.1, !d.2)

/-- The optional dart is the forbidden immediate reversal at the next step. -/
def walk (s : Dart E → V) (y : V) : Option (Dart E) → V → List (Dart E) → Prop
  | _, x, [] => x = y
  | ban, x, d :: ds =>
    s d = x ∧ ban ≠ some d ∧ walk s y (some (rev d)) (s (rev d)) ds

def ports (F : Finset E) := F ×ˢ ({false, true} : Finset Bool)

private theorem atPort {F : Finset E} (d : Dart E) (h : d.1 ∈ F) :
    d ∈ ports F := mem_product.mpr ⟨h, by cases d.2 <;> simp⟩

/-- A vertex outside the old set must be visited internally.
At that turn, the reverse of the arrival differs from the departure. -/
private theorem turn [DecidableEq V] (s : Dart E → V) (old : Finset V) (F : Finset E)
    (v y : V) (nv : v ∉ old) (hy : y ∈ old)
    (ds : List (Dart E)) (ban : Option (Dart E)) (x : V)
    (path : walk s y ban x ds)
    (prev : x = v → ∃ d ∈ ports F, ban = some d ∧ s d = v)
    (covered : ∀ d ∈ ds, d.1 ∉ F → s d ∈ old ∧ s (rev d) ∈ old)
    (hit : x = v ∨ ∃ d ∈ ds, s d = v ∨ s (rev d) = v) :
    1 < ((ports F).filter (fun a => s a = v)).card := by
  induction ds generalizing x ban with
  | nil =>
    have xv : x = v := by simpa using hit
    have xy : x = y := path
    exact (nv ((xy.symm.trans xv) ▸ hy)).elim
  | cons d ds ih =>
    obtain ⟨sx, diff, tail⟩ := path
    have inF (h : s d = v ∨ s (rev d) = v) : d.1 ∈ F := by
      by_contra out
      have both := covered d (by simp) out
      rcases h with a | a
      · exact nv (a ▸ both.1)
      · exact nv (a ▸ both.2)
    by_cases xv : x = v
    · obtain ⟨a, ha, ba, sa⟩ := prev xv
      have sd := sx.trans xv
      exact one_lt_card.mpr ⟨a, mem_filter.mpr ⟨ha, sa⟩, d,
        mem_filter.mpr ⟨atPort d (inF (.inl sd)), sd⟩, fun eq => diff (by rwa [← eq])⟩
    refine ih _ _ tail (fun e => ⟨rev d, atPort _ (inF (.inr e)), rfl, e⟩)
      (fun a ha => covered a (List.mem_cons_of_mem _ ha)) ?_
    obtain ⟨a, ha, touch⟩ := hit.resolve_left xv
    rcases List.mem_cons.mp ha with rfl | later
    · exact .inl (touch.resolve_left (fun h => xv (sx.symm.trans h)))
    · exact .inr ⟨a, later, touch⟩

/-- The first fresh edge has a dart at an old vertex. -/
private theorem entry (s : Dart E → V) (old : Finset V) (F : Finset E) (y : V)
    (ds : List (Dart E)) (ban : Option (Dart E)) (x : V) (hx : x ∈ old)
    (path : walk s y ban x ds)
    (covered : ∀ d ∈ ds, d.1 ∉ F → s d ∈ old ∧ s (rev d) ∈ old)
    (hit : ∃ d ∈ ds, d.1 ∈ F) :
    ∃ a ∈ ports F, s a ∈ old := by
  induction ds generalizing x ban with
  | nil => simp at hit
  | cons d ds ih =>
    obtain ⟨sx, _, tail⟩ := path
    by_cases h : d.1 ∈ F
    · exact ⟨d, atPort d h, sx.symm ▸ hx⟩
    refine ih _ _ (covered d (by simp) h).2 tail
      (fun a ha => covered a (List.mem_cons_of_mem _ ha)) ?_
    obtain ⟨a, ha, haF⟩ := hit
    exact ⟨a, (List.mem_cons.mp ha).resolve_left (fun eq => h (eq ▸ haF)), haF⟩

/-- F is the nonempty set of fresh edge identities. Each is traversed,
and traversals outside F have both endpoints old. Repetitions are allowed. -/
theorem walkGain [DecidableEq V] (s : Dart E → V) (old : Finset V) (F : Finset E)
    (x y : V) (ds : List (Dart E)) (hx : x ∈ old) (hy : y ∈ old)
    (path : walk s y none x ds) (fresh : F.Nonempty)
    (used : ∀ e ∈ F, ∃ d ∈ ds, d.1 = e)
    (covered : ∀ d ∈ ds, d.1 ∉ F → s d ∈ old ∧ s (rev d) ∈ old) :
    ((ports F).image s \ old).card + 1 ≤ F.card := by
  classical
  let newV := (ports F).image s \ old
  have degree (v) (hv : v ∈ newV) : 2 ≤ ((ports F).filter (fun d => s d = v)).card := by
    obtain ⟨img, nv⟩ := mem_sdiff.mp hv
    obtain ⟨a, ha, sa⟩ := mem_image.mp img
    obtain ⟨d, hd, same⟩ := used a.1 (mem_product.mp ha).1
    refine turn s old F v y nv hy ds none x path
      (fun e => (nv (e ▸ hx)).elim) covered (.inr ⟨d, hd, ?_⟩)
    have eq : d = a ∨ rev d = a := by
      rcases d with ⟨e, i⟩
      rcases a with ⟨f, j⟩
      change e = f at same
      subst f
      cases i <;> cases j <;> simp [rev]
    rcases eq with h | h
    · exact .inl (h.symm ▸ sa)
    · exact .inr (by rw [h, sa])
  have lower := Finset.sum_le_sum degree
  rw [sum_const, Nat.nsmul_eq_mul, sum_card_fiberwise_eq_card_filter] at lower
  obtain ⟨e, he⟩ := fresh
  obtain ⟨d, hd, same⟩ := used e he
  obtain ⟨a, ha, olda⟩ := entry s old F y ds none x hx path covered
    ⟨d, hd, same.symm ▸ he⟩
  have lt : ((ports F).filter (fun a => s a ∈ newV)).card < (ports F).card := by
    apply card_lt_card
    refine ⟨filter_subset _ _, fun sub => ?_⟩
    exact (mem_sdiff.mp (mem_filter.mp (sub ha)).2).2 olda
  have total : (ports F).card = F.card * 2 := by simp [ports]
  change newV.card + 1 ≤ F.card
  omega

#print axioms MenuCheck.walkGain

section Directed

/-- A path of a given length to a tap, disjoint from the cut.
In particular, length zero is tested at the starting vertex. -/
def bypass (arc : V → V → Prop) (tap : V → Prop) (K : Finset V) : ℕ → V → Prop
  | 0, v => v ∉ K ∧ tap v
  | n + 1, v => v ∉ K ∧ ∃ w, arc v w ∧ bypass arc tap K n w

private theorem avoids {arc : V → V → Prop} {tap : V → Prop} {K : Finset V}
    {n : ℕ} {v : V} (p : bypass arc tap K n v) : v ∉ K := by
  cases n <;> exact p.1

variable [DecidableEq V]

/-- U are the chosen owners, W outside owners and Q the explicit real
endpoints. The hypotheses say that paths must first reach their owner
and must continue from each chosen owner to another kept vertex. -/
theorem liftCut (arc : V → V → Prop) (tap : V → Prop) (rep : V → V)
    (I U W Q : Finset V) (loss : ℕ)
    (sep : Disjoint U W) (inj : Set.InjOn rep ↑(U ∪ W : Finset V))
    (inside : (U ∪ W).image rep ⊆ I) (excess : Q.card + loss ≤ U.card)
    (initial : ∀ K u, u ∈ U ∪ W → ∀ n, bypass arc tap K n (rep u) →
      ∃ j, bypass arc tap K j u)
    (stretch : ∀ K u, u ∈ U → ∀ n, bypass arc tap K n u →
      ∃ v ∈ U ∪ (Q ∪ W), ∃ j < n, bypass arc tap K j v) :
    ∃ K : Finset V, K.card + loss ≤ I.card ∧
      ∀ x ∈ I, ∀ n, ¬bypass arc tap K n x := by
  let rem := I \ (U ∪ W).image rep
  let K := rem ∪ (Q ∪ W)
  refine ⟨K, ?_, ?_⟩
  · have count : rem.card + (U.card + W.card) = I.card := by
      have part := card_sdiff_add_card_eq_card inside
      rw [card_image_of_injOn inj, card_union_of_disjoint sep] at part
      exact part
    have upper : K.card ≤ rem.card + (Q ∪ W).card := card_union_le _ _
    have bound := card_union_le Q W
    omega
  · have impossible (n : ℕ) : ∀ u ∈ U, ¬bypass arc tap K n u := by
      induction n using Nat.strong_induction_on with
      | h n ih =>
        intro u hu hit
        obtain ⟨v, hv, j, lt, tail⟩ := stretch K u hu n hit
        rcases mem_union.mp hv with inU | cut
        · exact ih j lt v inU tail
        · exact avoids tail (mem_union.mpr (.inr cut))
    intro x hx n hit
    have selected : x ∈ (U ∪ W).image rep := by
      by_contra outside
      exact avoids hit (mem_union.mpr (.inl (mem_sdiff.mpr ⟨hx, outside⟩)))
    obtain ⟨u, hu, rfl⟩ := mem_image.mp selected
    obtain ⟨j, tail⟩ := initial K u hu n hit
    rcases mem_union.mp hu with inU | inW
    · exact impossible j u inU tail
    · exact avoids tail (mem_union.mpr (.inr (mem_union.mpr (.inr inW))))

#print axioms MenuCheck.liftCut

end Directed
end MenuCheck
