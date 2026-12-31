import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.Submodule.Range
import Mathlib.Tactic.Abel

/- Formal checks for the hour-three grouping argument.
A mask is a finite subset of the coordinate set. -/
namespace RelationCut
open Finset

variable {ι : Type*} [DecidableEq ι]

def toggle (i : ι) (A : Finset ι) : Finset ι :=
  if i ∈ A then A.erase i else insert i A

theorem toggleTwice (i : ι) : Function.Involutive (toggle i) := by
  intro A
  by_cases hi : i ∈ A
  · simp [toggle, hi, insert_erase hi]
  · simp [toggle, hi, erase_insert hi]

variable [Fintype ι]

/-- In each coordinate, a strict majority contains both ends of some edge. -/
theorem majorityEdge (S : Finset (Finset ι))
    (big : Fintype.card (Finset ι) < 2 * S.card) (i : ι) :
    ∃ A ∈ S, i ∉ A ∧ insert i A ∈ S := by
  have meet : ¬ Disjoint S (S.image (toggle i)) := by
    intro dis
    have bound := card_le_univ (S ∪ S.image (toggle i))
    rw [card_union_of_disjoint dis, card_image_of_injective S (toggleTwice i).injective] at bound
    omega
  obtain ⟨B, hB, hb⟩ := not_disjoint_iff.mp meet
  obtain ⟨A, hA, rfl⟩ := mem_image.mp hb
  by_cases hi : i ∈ A
  · rw [toggle, if_pos hi] at hB
    exact ⟨A.erase i, hB, by simp, by simpa only [insert_erase hi] using hA⟩
  · rw [toggle, if_neg hi] at hB
    exact ⟨A, hA, hi, hB⟩

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- An affine function with values in a submodule on more than half the
binary masks takes values in the same submodule on every mask. -/
theorem affineMajority (L : Submodule ℝ W) (offset : W) (slope : ι → W)
    (S : Finset (Finset ι)) (big : Fintype.card (Finset ι) < 2 * S.card)
    (inside : ∀ A ∈ S, offset + ∑ i ∈ A, slope i ∈ L) :
    ∀ A : Finset ι, offset + ∑ i ∈ A, slope i ∈ L := by
  have each (i : ι) : slope i ∈ L := by
    obtain ⟨A, ha, fresh, hb⟩ := majorityEdge S big i
    have diff := L.sub_mem (inside _ hb) (inside _ ha)
    rw [sum_insert fresh] at diff
    convert diff using 1
    abel
  have sums (A : Finset ι) : ∑ i ∈ A, slope i ∈ L :=
    L.sum_mem (fun i _ => each i)
  obtain ⟨A, ha⟩ := card_pos.mp (show 0 < S.card by omega)
  have zero := L.sub_mem (inside A ha) (sums A)
  rw [add_sub_cancel_right] at zero
  exact fun B => L.add_mem zero (sums B)

/-- The image of one group on any signal lies in L if its image on
the common relations lies in L and the group is silent on a majority. -/
theorem oneGroup (K : Submodule ℝ V) (L : Submodule ℝ W)
    (c : Finset ι → V) (offset : V) (slope : ι → V)
    (affine : ∀ A, c A - (offset + ∑ i ∈ A, slope i) ∈ K)
    (part : V →ₗ[ℝ] W) (images : ∀ v ∈ K, part v ∈ L)
    (S : Finset (Finset ι)) (big : Fintype.card (Finset ι) < 2 * S.card)
    (silent : ∀ A ∈ S, part (c A) = 0) :
    ∀ A, part (c A) ∈ L := by
  have diff (A : Finset ι) :
      part (c A) - (part offset + ∑ i ∈ A, part (slope i)) ∈ L := by
    simpa only [map_sub, map_add, map_sum] using images _ (affine A)
  have onS (A : Finset ι) (ha : A ∈ S) :
      part offset + ∑ i ∈ A, part (slope i) ∈ L := by
    have h := L.neg_mem (diff A)
    simpa only [silent A ha, zero_sub, neg_neg] using h
  intro A
  have h := affineMajority L (part offset) (fun i => part (slope i)) S big onS A
  simpa only [sub_add_cancel] using L.add_mem (diff A) h

/-- The whole reading belongs to the span charged once for excluded positions
and the images of the same relation space K under all the cuts. -/
theorem allGroups {G : Type*} [Fintype G]
    (K : Submodule ℝ V) (L : Submodule ℝ W)
    (c : Finset ι → V) (offset : V) (slope : ι → V)
    (affine : ∀ A, c A - (offset + ∑ i ∈ A, slope i) ∈ K)
    (readout excluded : V →ₗ[ℝ] W) (part : G → V →ₗ[ℝ] W)
    (decomp : ∀ v, readout v = excluded v + ∑ g, part g v)
    (keep : ∀ v, excluded v ∈ L)
    (images : ∀ g, ∀ v ∈ K, part g v ∈ L)
    (silent : ∀ g, ∃ S : Finset (Finset ι),
        Fintype.card (Finset ι) < 2 * S.card ∧ ∀ A ∈ S, part g (c A) = 0) :
    ∀ A, readout (c A) ∈ L := by
  intro A
  rw [decomp]
  apply L.add_mem (keep _)
  apply L.sum_mem
  intro g _
  obtain ⟨S, big, off⟩ := silent g
  exact oneGroup K L c offset slope affine (part g) (images g) S big off A

variable {U H : Type*} [AddCommGroup U] [Module ℝ U] [AddCommGroup H] [Module ℝ H]

omit [DecidableEq ι] [Fintype ι] in
/-- The mask-dependent expressions E A h and a fixed expression fixed h
have the same image under B. After applying each placement their difference
is in the common K. No restriction on the chosen coefficients is used. -/
theorem affineFromKernel (K : Submodule ℝ V) (B : U →ₗ[ℝ] H)
    (D₀ : U →ₗ[ℝ] V) (D : ι → U →ₗ[ℝ] V)
    (kernel₀ : ∀ z, B z = 0 → D₀ z ∈ K)
    (kernel : ∀ i z, B z = 0 → D i z ∈ K)
    (E : Finset ι → H → U) (fixed : H → U)
    (basis : ∀ A h, B (E A h) = h) (ref : ∀ h, B (fixed h) = h)
    (h : H) (A : Finset ι) :
    (D₀ (E A h) + ∑ i ∈ A, D i (E A h)) -
    (D₀ (fixed h) + ∑ i ∈ A, D i (fixed h)) ∈ K := by
  have hz : B (E A h - fixed h) = 0 := by rw [map_sub, basis, ref, sub_self]
  have hs : ∑ i ∈ A, D i (E A h - fixed h) ∈ K :=
    K.sum_mem (fun i _ => kernel i _ hz)
  have both := K.add_mem (kernel₀ _ hz) hs
  simp only [map_sub, sum_sub_distrib] at both
  convert both using 1
  abel

/-- All intercept and one-coordinate readings belong to the *one*
subspace generated by excluded positions and the cut images of K.
The hypotheses on D₀ and D are the kernel containments in equation (8). -/
theorem fullCut {G : Type*} [Fintype G]
    (K : Submodule ℝ V) (B : U →ₗ[ℝ] H)
    (D₀ : U →ₗ[ℝ] V) (D : ι → U →ₗ[ℝ] V)
    (kernel₀ : ∀ z, B z = 0 → D₀ z ∈ K)
    (kernel : ∀ i z, B z = 0 → D i z ∈ K)
    (E : Finset ι → H → U) (fixed : H → U)
    (basis : ∀ A h, B (E A h) = h) (ref : ∀ h, B (fixed h) = h)
    (readout excluded : V →ₗ[ℝ] W) (part : G → V →ₗ[ℝ] W)
    (zero : ∀ v ∈ K, readout v = 0)
    (decomp : ∀ v, readout v = excluded v + ∑ g, part g v)
    (silent : ∀ g, ∃ S : Finset (Finset ι), Fintype.card (Finset ι) < 2 * S.card ∧
      ∀ A ∈ S, ∀ h, part g (D₀ (E A h) + ∑ i ∈ A, D i (E A h)) = 0) :
    Submodule.span ℝ (Set.range (fun h => readout (D₀ (fixed h))) ∪
        Set.range (fun p : ι × H => readout (D p.1 (fixed p.2)))) ≤
      LinearMap.range excluded ⊔ ⨆ g, K.map (part g) := by
  let L : Submodule ℝ W := LinearMap.range excluded ⊔ ⨆ g, K.map (part g)
  have keep (v : V) : excluded v ∈ L :=
    Submodule.mem_sup_left (LinearMap.mem_range_self excluded v)
  have images (g : G) (v : V) (hv : v ∈ K) : part g v ∈ L :=
    Submodule.mem_sup_right
      (Submodule.mem_iSup_of_mem (p := fun g => K.map (part g)) g
        (Submodule.mem_map_of_mem hv))
  have all (h : H) (A : Finset ι) :
      readout (D₀ (fixed h) + ∑ i ∈ A, D i (fixed h)) ∈ L := by
    have affine := affineFromKernel K B D₀ D kernel₀ kernel E fixed basis ref h
    have hzero := zero _ (affine A)
    rw [map_sub, sub_eq_zero] at hzero
    rw [← hzero]
    apply allGroups K L (fun M => D₀ (E M h) + ∑ i ∈ M, D i (E M h))
      (D₀ (fixed h)) (fun i => D i (fixed h)) affine
      readout excluded part decomp keep images _ A
    intro g
    obtain ⟨S, big, off⟩ := silent g
    exact ⟨S, big, fun M hm => off M hm h⟩
  have base (h : H) : readout (D₀ (fixed h)) ∈ L := by
    simpa using all h ∅
  apply Submodule.span_le.mpr
  rintro _ (⟨h, rfl⟩ | ⟨⟨i,h⟩, rfl⟩)
  · exact base h
  · have diff := L.sub_mem (all h {i}) (base h)
    simpa only [sum_singleton, map_add, add_sub_cancel_left] using diff

variable {σ : Type*}

/-- Check the chaining of exchanges in equation (6). Each frame lists
the coordinate vectors of a block. Frames beyond the last may be empty.
For each incoming coordinate, one representation uses it with nonzero
weight and uses only the preceding block for all its other coordinates. -/
theorem exchangeKernel (B : U →ₗ[ℝ] H) (base : H →ₗ[ℝ] U) (g : H)
    (labels : σ → U) (frame : ℕ → Set U)
    (onto : Submodule.span ℝ (⋃ j, frame j) = ⊤)
    (init : ∀ v ∈ frame 0, base (B v) = v)
    (sectionB : ∀ y, B (base y) = y)
    (same : ∀ a, B (labels a) = g) (pure : ∃ a, labels a = base g)
    (ex : ∀ j v, v ∈ frame (j+1) →
      ∃ a p, p ≠ (0 : ℝ) ∧ labels a - p • v ∈ Submodule.span ℝ (frame j)) :
    ∀ v, B v = 0 → v ∈ Submodule.span ℝ (Set.range labels) := by
  let M := Submodule.span ℝ (Set.range labels)
  let T := M ⊔ LinearMap.range base
  have lab (a : σ) : labels a ∈ M := Submodule.subset_span ⟨a, rfl⟩
  have block (j : ℕ) : Submodule.span ℝ (frame j) ≤ T := by
    induction j with
    | zero =>
      apply Submodule.span_le.mpr
      intro v hv
      exact Submodule.mem_sup_right (LinearMap.mem_range.mpr ⟨B v, init v hv⟩)
    | succ j ih =>
      apply Submodule.span_le.mpr
      intro v hv
      obtain ⟨a,p,hp,hrest⟩ := ex j v hv
      have ha : labels a ∈ T := Submodule.mem_sup_left (lab a)
      have h := T.sub_mem ha (ih hrest)
      rw [sub_sub_cancel] at h
      exact (T.smul_mem_iff hp).mp h
  have cover : (⊤ : Submodule ℝ U) ≤ T := by
    rw [← onto]
    apply Submodule.span_le.mpr
    intro v hv
    obtain ⟨j,hj⟩ := Set.mem_iUnion.mp hv
    exact block j (Submodule.subset_span hj)
  have stable : M ≤ M.comap (base.comp B) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨a,rfl⟩
    change base (B (labels a)) ∈ M
    obtain ⟨b,hb⟩ := pure
    rw [same, ← hb]
    exact lab b
  intro v hv
  have vt : v ∈ T := cover Submodule.mem_top
  obtain ⟨x,hx,y,hy,rfl⟩ := Submodule.mem_sup.mp vt
  obtain ⟨w,rfl⟩ := LinearMap.mem_range.mp hy
  have back : base (B x) ∈ M := stable hx
  rw [map_add, sectionB, add_eq_zero_iff_neg_eq] at hv
  rw [← hv, map_neg]
  exact M.add_mem hx (M.neg_mem back)

/-- Each placed kernel vector is an actual common relation if all the
placed label expressions are available and the output factors through B. -/
theorem placeKernel (B : U →ₗ[ℝ] H) (D : U →ₗ[ℝ] V) (readout : V →ₗ[ℝ] W)
    (P : Submodule ℝ V) (labels : σ → U)
    (covered : ∀ z, B z = 0 → z ∈ Submodule.span ℝ (Set.range labels))
    (available : ∀ a, D (labels a) ∈ P)
    (kill : ∀ z, B z = 0 → readout (D z) = 0) :
    ∀ z, B z = 0 → D z ∈ P ⊓ LinearMap.ker readout := by
  have inc : Submodule.span ℝ (Set.range labels) ≤ P.comap D := by
    apply Submodule.span_le.mpr
    rintro _ ⟨a,rfl⟩
    exact available a
  intro z hz
  exact ⟨inc (covered z hz), LinearMap.mem_ker.mpr (kill z hz)⟩

/-- Each label occurs. At each coordinate either an edge has that
label or a triple with that coordinate realizes one entire parity class.
All bits outside the indicated edge or triple are held fixed. -/
structure RichLabels (tag : Finset ι → σ) : Prop where
  occurs : ∀ a, ∃ A, tag A = a
  patterns : ∀ a i, ∃ A : Finset ι, i ∉ A ∧ (
    (tag A = a ∧ tag (insert i A) = a) ∨
    ∃ j k : ι, j ∉ A ∧ k ∉ A ∧ i ≠ j ∧ i ≠ k ∧ j ≠ k ∧ (
      (tag A = a ∧ tag (insert i (insert j A)) = a ∧
        tag (insert i (insert k A)) = a ∧ tag (insert j (insert k A)) = a) ∨
      (tag (insert i A) = a ∧ tag (insert j A) = a ∧ tag (insert k A) = a ∧
        tag (insert i (insert j (insert k A))) = a)))

omit [Fintype ι] in
/-- Check the affine spanning step for an individual label. -/
theorem fiber (tag : Finset ι → σ) (rich : RichLabels tag) (a : σ)
    (P : Submodule ℝ V) (b : V) (s : ι → V)
    (inside : ∀ A, tag A = a → b + ∑ i ∈ A, s i ∈ P) :
    b ∈ P ∧ ∀ i, s i ∈ P := by
  have slope (i : ι) : s i ∈ P := by
    obtain ⟨A,hi,pats⟩ := rich.patterns a i
    rcases pats with ⟨ha,hb⟩ | ⟨j,k,hj,hk,ij,ik,jk,p⟩
    · have diff := P.sub_mem (inside _ hb) (inside _ ha)
      rw [sum_insert hi] at diff
      convert diff using 1
      abel
    apply (P.smul_mem_iff (two_ne_zero : (2 : ℝ) ≠ 0)).mp
    rw [two_smul]
    have ij' : i ∉ insert j A := by simp [ij,hi]
    have ik' : i ∉ insert k A := by simp [ik,hi]
    have jk' : j ∉ insert k A := by simp [jk,hj]
    have ijk' : i ∉ insert j (insert k A) := by simp [ij,ik,hi]
    rcases p with ⟨ha,hb,hc,hd⟩ | ⟨ha,hb,hc,hd⟩
    · have diff := P.sub_mem (P.add_mem (inside _ hb) (inside _ hc))
        (P.add_mem (inside _ hd) (inside _ ha))
      simp only [sum_insert ij', sum_insert ik', sum_insert jk',
        sum_insert hj, sum_insert hk] at diff
      convert diff using 1
      abel
    · have diff := P.sub_mem (P.add_mem (inside _ ha) (inside _ hd))
        (P.add_mem (inside _ hb) (inside _ hc))
      simp only [sum_insert ijk', sum_insert jk', sum_insert hi,
        sum_insert hj, sum_insert hk] at diff
      convert diff using 1
      abel
  obtain ⟨A,hA⟩ := rich.occurs a
  have sA : ∑ i ∈ A, s i ∈ P := P.sum_mem (fun i _ => slope i)
  have intercept := P.sub_mem (inside _ hA) sA
  rw [add_sub_cancel_right] at intercept
  exact ⟨intercept,slope⟩

/-- Combine the exchange, parity and grouping checks. P is the coefficient
space of the preceding payloads, containing the earlier direction g on
every mask. The only part of P cut up below is its true readout kernel. -/
theorem exchangeCut {G : Type*} [Fintype G]
    (tag : Finset ι → σ) (rich : RichLabels tag)
    (B : U →ₗ[ℝ] H) (base : H →ₗ[ℝ] U) (g : H)
    (E : σ → H → U) (frame : ℕ → Set U)
    (onto : Submodule.span ℝ (⋃ j, frame j) = ⊤)
    (init : ∀ v ∈ frame 0, base (B v) = v)
    (sectionB : ∀ y, B (base y) = y)
    (basis : ∀ a h, B (E a h) = h)
    (pure : ∃ a, E a g = base g)
    (ex : ∀ j v, v ∈ frame (j+1) →
        ∃ a p, p ≠ (0 : ℝ) ∧ E a g - p • v ∈ Submodule.span ℝ (frame j))
    (D₀ : U →ₗ[ℝ] V) (D : ι → U →ₗ[ℝ] V)
    (P : Submodule ℝ V)
    (prior : ∀ A, D₀ (E (tag A) g) + ∑ i ∈ A, D i (E (tag A) g) ∈ P)
    (readout excluded : V →ₗ[ℝ] W) (part : G → V →ₗ[ℝ] W)
    (kill₀ : ∀ z, B z = 0 → readout (D₀ z) = 0)
    (kill : ∀ i z, B z = 0 → readout (D i z) = 0)
    (decomp : ∀ v, readout v = excluded v + ∑ j, part j v)
    (silent : ∀ j, ∃ S : Finset (Finset ι), Fintype.card (Finset ι) < 2 * S.card ∧
        ∀ A ∈ S, ∀ h, part j (D₀ (E (tag A) h) + ∑ i ∈ A, D i (E (tag A) h)) = 0) :
    Submodule.span ℝ (Set.range (fun h => readout (D₀ (base h))) ∪
        Set.range (fun p : ι × H => readout (D p.1 (base p.2)))) ≤
      LinearMap.range excluded ⊔ ⨆ j, (P ⊓ LinearMap.ker readout).map (part j) := by
  let labels : σ → U := fun a => E a g
  have covered := exchangeKernel B base g labels frame onto init sectionB
    (fun a => basis a g) pure ex
  have available (a : σ) : D₀ (labels a) ∈ P ∧ ∀ i, D i (labels a) ∈ P := by
    apply fiber tag rich a P (D₀ (labels a)) (fun i => D i (labels a))
    intro A hA
    simpa only [hA, labels] using prior A
  have intercept := placeKernel B D₀ readout P labels covered
    (fun a => (available a).1) kill₀
  have slope (i : ι) := placeKernel B (D i) readout P labels covered
    (fun a => (available a).2 i) (kill i)
  exact fullCut (P ⊓ LinearMap.ker readout) B D₀ D intercept slope
    (fun A => E (tag A)) base (fun A => basis (tag A)) sectionB readout excluded part
    (fun _ hz => LinearMap.mem_ker.mp hz.2) decomp silent

/-- Equal-width control. With no excluded positions, group each pure
basis together. On a generating vector the part is either zero or the
entire readout. All the cut images stay in the prior readout space. -/
theorem pureCut {G : Type*} (generators : Set V)
    (readout : V →ₗ[ℝ] W) (part : G → V →ₗ[ℝ] W)
    (whole : ∀ j, ∀ v ∈ generators, part j v = 0 ∨ part j v = readout v) :
    (⨆ j, (Submodule.span ℝ generators ⊓ LinearMap.ker readout).map (part j)) ≤
      (Submodule.span ℝ generators).map readout := by
  let P := Submodule.span ℝ generators
  apply iSup_le
  intro j
  have h : P ≤ (P.map readout).comap (part j) := by
    apply Submodule.span_le.mpr
    intro v hv
    change part j v ∈ P.map readout
    rcases whole j v hv with hz | hall
    · rw [hz]
      exact Submodule.zero_mem _
    · rw [hall]
      exact Submodule.mem_map_of_mem (Submodule.subset_span hv)
  intro y hy
  obtain ⟨v,hv,rfl⟩ := Submodule.mem_map.mp hy
  exact h hv.1

/-- The strict majority hypothesis of affineMajority cannot be replaced
by half. On one bit, the nonzero slope vanishes at the empty mask. -/
theorem halfControl :
    ∃ S : Finset (Finset (Fin 1)), Fintype.card (Finset (Fin 1)) = 2 * S.card ∧
      (∀ A ∈ S, (∑ _i ∈ A, (1 : ℝ)) = 0) ∧
       ∃ A : Finset (Fin 1), (∑ _i ∈ A, (1 : ℝ)) ≠ 0 := by
  refine ⟨{∅}, ?_, ?_, {0}, ?_⟩
  · simp
  · intro A hA
    simp only [mem_singleton] at hA
    simp [hA]
  · simp

#print axioms toggleTwice
#print axioms majorityEdge
#print axioms affineMajority
#print axioms oneGroup
#print axioms allGroups
#print axioms affineFromKernel
#print axioms fullCut
#print axioms exchangeKernel
#print axioms placeKernel
#print axioms fiber
#print axioms exchangeCut
#print axioms pureCut
#print axioms halfControl
end RelationCut
