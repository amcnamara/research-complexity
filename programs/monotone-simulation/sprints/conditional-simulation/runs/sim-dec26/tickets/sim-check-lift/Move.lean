import Seed
import Mathlib.GroupTheory.Perm.ViaEmbedding

/- Realize all inner slot shuffles by changes of the common outer seed.
   A color is a physical group, the reserve, or a singleton fixed bit.
   The partition is shared, while the set of highs may vary by word. -/
namespace LiftCheck
open Finset
noncomputable section
variable {α ι : Type} [DecidableEq α]

def slots : List (Block α) → Finset α
  | [] => ∅
  | B :: L => B.slot.image B.pos ∪ slots L

def separate (B D : Block α) := ∀ i j, B.pos i ≠ D.pos j

def legal (c : α → ι) (X : Finset α) (B : Block α) :=
  Function.Injective B.pos ∧ (∀ i, B.pos i ∉ X) ∧ (∀ i j, c (B.pos i) = c (B.pos j))

theorem outside {z : α} {L : List (Block α)} (hz : z ∈ slots L) :
    ∃ D ∈ L, ∃ j, D.pos j = z := by
  induction L with
  | nil => simp [slots] at hz
  | cons B L ih =>
    rcases mem_union.mp hz with h | h
    · obtain ⟨i, _, he⟩ := mem_image.mp h
      exact ⟨B, List.mem_cons_self .., i, he⟩
    obtain ⟨D, hd, j, he⟩ := ih h
    exact ⟨D, List.mem_cons_of_mem _ hd, j, he⟩

theorem extend (c : α → ι) (X K H : Finset α) (L : List (Block α))
    (ok : ∀ B ∈ L, legal c X B) (apart : L.Pairwise separate)
    (fresh : ∀ B ∈ L, ∀ i, B.pos i ∉ H)
    (prior : ∃ e : Equiv.Perm α, (∀ z, c (e z) = c z) ∧ X.image e = X ∧
       K.image e = H ∪ slots L) :
    everyChoice (fun T => ∃ e : Equiv.Perm α, (∀ z, c (e z) = c z) ∧
      X.image e = X ∧ K.image e = T) L H := by
  induction L generalizing H with
  | nil => simpa only [slots, union_empty, everyChoice] using prior
  | cons B L ih =>
    intro π
    obtain ⟨e, ec, ex, ek⟩ := prior
    obtain ⟨hi, hx, hc⟩ := ok B (List.mem_cons_self ..)
    obtain ⟨hd, ht⟩ := List.pairwise_cons.mp apart
    let incl : Fin B.n ↪ α := ⟨B.pos, hi⟩
    let ρ := π.viaEmbedding incl
    have same (z : α) (hz : ∀ i, B.pos i ≠ z) : ρ z = z := by
      apply Equiv.Perm.viaEmbedding_apply_of_not_mem
      rintro ⟨i, hi'⟩
      exact hz i hi'
    have unchanged (S : Finset α) (hs : ∀ i, B.pos i ∉ S) : S.image ρ = S := by
      exact (image_congr (g := id) (fun z hz => same z
        (fun i h => hs i (h.symm ▸ hz)))).trans image_id
    have maps (i : Fin B.n) : ρ (B.pos i) = B.pos (π i) :=
      Equiv.Perm.viaEmbedding_apply π incl i
    have rc (z : α) : c (ρ z) = c z := by
      by_cases hz : ∃ i, B.pos i = z
      · obtain ⟨i, rfl⟩ := hz
        rw [maps, hc]
      · rw [same z (not_exists.mp hz)]
    have hl : ∀ i, B.pos i ∉ slots L := by
      intro i hm
      obtain ⟨D, hD, j, hj⟩ := outside hm
      exact hd D hD i j hj.symm
    apply ih _ (fun D hD => ok D (List.mem_cons_of_mem _ hD)) ht
    · intro D hD j hm
      rcases mem_union.mp hm with h | h
      · exact fresh D (List.mem_cons_of_mem _ hD) j h
      obtain ⟨i, _, he⟩ := mem_image.mp h
      exact hd D hD i j he
    · refine ⟨e.trans ρ, fun z => (rc _).trans (ec z), ?_, ?_⟩
      · change X.image (ρ ∘ e) = X
        rw [← image_image, ex, unchanged X hx]
      change K.image (ρ ∘ e) = _
      rw [← image_image, ek, slots, image_union, image_union,
        unchanged H (fresh B (List.mem_cons_self ..)), unchanged (slots L) hl,
        image_image, image_image, union_assoc]
      exact congrArg (fun A => H ∪ (A ∪ slots L)) (image_congr fun i _ => maps i)

abbrev Seed (c : α → ι) := {s : Equiv.Perm α // ∀ z, c (s z) = c z}

/-- Every slot choice gives the same acceptance average over the group
    permutations, with any Boolean test on the high set and hidden set. -/
theorem changeSeed (c : α → ι) (X : Finset α) (L : List (Block α))
    (ok : ∀ B ∈ L, legal c X B) (apart : L.Pairwise separate)
    (A : Finset α → Finset α → ℝ) :
    everyChoice (fun T => ∃ e : Equiv.Perm (Seed c), ∀ s : Seed c,
      A (X.image s.val) (T.image s.val) =
      A (X.image (e s).val) ((slots L).image (e s).val)) L ∅ := by
  have tr := extend c X (slots L) ∅ L ok apart (by simp)
    ⟨Equiv.refl _, by simp, by simp, by simp⟩
  suffices aux : ∀ (M : List (Block α)) (H : Finset α),
      everyChoice (fun T => ∃ e : Equiv.Perm α, (∀ z, c (e z) = c z) ∧
        X.image e = X ∧ (slots L).image e = T) M H →
      everyChoice (fun T => ∃ e : Equiv.Perm (Seed c), ∀ s : Seed c,
        A (X.image s.val) (T.image s.val) =
        A (X.image (e s).val) ((slots L).image (e s).val)) M H from aux L ∅ tr
  intro M
  induction M with
  | cons B M ih => exact fun _ h π => ih _ (h π)
  | nil =>
    intro H h
    obtain ⟨e, ec, ex, ek⟩ := h
    have iff (s : Equiv.Perm α) :
        (∀ z, c (s z) = c z) ↔ (∀ z, c ((s*e) z) = c z) := by
      constructor
      · exact fun hs z => (hs (e z)).trans (ec z)
      intro hs z
      obtain ⟨u, rfl⟩ := e.surjective z
      exact (hs u).trans (ec u).symm
    refine ⟨Equiv.subtypeEquiv (Equiv.mulRight e) iff, ?_⟩
    intro s
    change _ = A (X.image (s.val ∘ e)) ((slots L).image (s.val ∘ e))
    rw [← image_image, ← image_image, ex, ek]

/-- A single permutation seed, fixed across all words, suffices.
    The physical lift and the deterministic masks are templates. -/
theorem commonSeed [Fintype α] {W : Type} [DecidableEq W]
    (c : α → ι) [Fintype (Seed c)]
    (U : Finset W) (b δ : ℝ) (r d g : ℕ) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hr : 0 < r) (hδ : 0 < δ)
    (price : 2 * ((g:ℝ) + Real.log (2*r/δ)) ≤ b * (d - 1 : ℝ))
    (L : W → List (Block α)) (X : W → Finset α)
    (ok : ∀ x ∈ U, ∀ B ∈ L x, legal c (X x) B)
    (apart : ∀ x ∈ U, (L x).Pairwise separate)
    (count : ∀ x ∈ U, (L x).length ≤ r)
    (size : ∀ x ∈ U, ∀ B ∈ L x, d ≤ B.n + 1 ∧ B.slot.card ≤ g)
    (A : Finset α → Finset α → ℝ) (anti : ∀ P, Antitone (A P))
    (rng : ∀ P H, 0 ≤ A P H ∧ A P H ≤ 1)
    (mean : (Fintype.card (Seed c) : ℝ) * (U.card * δ) ≤
      ∑ x ∈ U, ∑ s : Seed c, randomMask b
        (fun T => A ((X x).image s.val) (T.image s.val)) (L x) ∅)
    (hit : Seed c → Finset W)
    (honest : ∀ x ∈ U, ∀ s : Seed c,
      A ((X x).image s.val) ((slots (L x)).image s.val) =
      if x ∈ hit s then 1 else 0) :
    ∃ s, (U.card : ℝ) * (δ/2) ≤ (U ∩ hit s).card := by
  haveI : Nonempty (Seed c) := ⟨⟨Equiv.refl _, fun _ => rfl⟩⟩
  refine freeze U b δ r d g hb hb' hr hδ price L
    (fun x (s : Seed c) T => A ((X x).image s.val) (T.image s.val))
    count size (fun _ _ _ _ _ h => anti _ (image_mono _ h))
    (fun _ _ _ _ => rng _ _) mean hit ?_
  intro x hx
  have h := changeSeed c (X x) (L x) (ok x hx) (apart x hx) A
  simp_rw [honest x hx] at h
  exact h

#print axioms changeSeed
#print axioms commonSeed
end
end LiftCheck
