import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Circuits.OfCircuit
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.Hardness
import CslibFrontier.Computability.Circuit.Boolean.NegationTransfer.Monotone

/- Use Cslib Frontier 377e003c2f0a2316cacab66131eab604dc40ad76
   with its own pinned Lean toolchain. -/
open Cslib Cslib.CryptoNotes.MonotoneMatching Cslib.Circuits Cslib.Circuits.Boolean

namespace PrefixCheck

variable {V W : Type} {t s l : ℕ}

def allEven (X : BipartiteGraph V) : Prop :=
  ∀ c : (toSimpleGraph X).ConnectedComponent, Even c.supp.ncard

theorem pm_even [Fintype V] {X : BipartiteGraph V} (p : HasPerfectMatching X) :
    allEven X := by
  classical
  obtain ⟨M, hM⟩ := p
  intro c
  rw [Set.ncard_eq_toFinset_card', Set.toFinset_card]
  exact c.even_card_of_isPerfectMatching hM

/-- A balanced total vertex count alone would not suffice. The witness
    supplies a closed union of components with odd cardinality. -/
theorem surplus_reject [Fintype V] {X : BipartiteGraph V} (hs : HasSurplus X) :
    ¬ allEven X := by
  classical
  obtain ⟨L, R, closed, more⟩ := hs
  let G := toSimpleGraph X
  let S := L.disjSum R
  have stable {v w : V ⊕ V} (h : G.Adj v w) : v ∈ S ↔ w ∈ S := by
    change (toSimpleGraph X).Adj v w at h
    rcases v with v | v <;> rcases w with w | w
    · exact (not_adj_inl_inl h).elim
    · simpa [S] using closed (v,w) (adj_inl_inr.mp h)
    · simpa [S] using (closed (w,v) (adj_inr_inl.mp h)).symm
    · exact (not_adj_inr_inr h).elim
  have path {v w} (p : G.Walk v w) : v ∈ S ↔ w ∈ S := by
    induction p with
    | nil => exact Iff.rfl
    | cons h _ ih => exact (stable h).trans ih
  intro he
  have total : Even S.card := by
    have maps : Set.MapsTo G.connectedComponentMk (S : Set (V ⊕ V))
        (↑(Finset.univ : Finset G.ConnectedComponent)) := by simp [Set.MapsTo]
    rw [Finset.card_eq_sum_card_fiberwise maps]
    apply Finset.even_sum
    intro c _
    by_cases h : ∃ v ∈ S, G.connectedComponentMk v = c
    · obtain ⟨v, hv, vc⟩ := h
      have part : S.filter (fun w => G.connectedComponentMk w = c) = c.supp.toFinset := by
        ext w
        simp only [Finset.mem_filter, Set.mem_toFinset, c.mem_supp_iff]
        refine ⟨And.right, fun wc => ⟨?_, wc⟩⟩
        obtain ⟨p⟩ := SimpleGraph.ConnectedComponent.eq.mp (vc.trans wc.symm)
        exact (path p).mp hv
      rw [part, ← Set.ncard_eq_toFinset_card']
      exact he c
    · have empty : S.filter (fun w => G.connectedComponentMk w = c) = ∅ := by
        ext w
        simp only [Finset.mem_filter, Finset.notMem_empty, iff_false]
        exact fun h' => h ⟨w, h'⟩
      rw [empty]
      exact ⟨0, rfl⟩
  rw [Nat.even_iff, Finset.card_disjSum] at total
  omega

/-- A right label y denotes the old right vertex σ y. -/
def relabel (σ : Equiv.Perm W) (X : BipartiteGraph W) : BipartiteGraph W :=
  {e | (e.1, σ e.2) ∈ X}

theorem aligned {G : BipartiteGraph W} (σ : Equiv.Perm W) (hard : HardToSeparate G t) :
    HardToSeparate (relabel σ G) t := by
  apply hard.reduce (relabel σ)
  · exact fun e => Or.inr ⟨(e.1, σ e.2), fun _ => Iff.rfl⟩
  · exact fun _ sub _ he => sub he
  · intro X _ pm
    obtain ⟨π, hp⟩ := hasPerfectMatching_iff.mp pm
    apply hasPerfectMatching_iff.mpr
    refine ⟨π.trans σ.symm, fun v => ?_⟩
    change (v, σ (σ.symm (π v))) ∈ X
    simpa using hp v
  · rintro X ⟨L, R, closed, gap⟩
    refine ⟨L, R.map σ.symm.toEmbedding, fun e he => ?_, by simpa using gap⟩
    rw [Finset.mem_map_equiv]
    exact closed (e.1, σ e.2) he

def decode (slot : Fin l → Option (W × W)) (x : BitString l) : BipartiteGraph W :=
  {e | ∃ i, slot i = some e ∧ x i = true}

/-- The exact accounting in input nodes and gates for a padded block.
    The unaligned padded graph G may add any vertices with twin edges.
    Its slots use the new right labels. Missing slots are set to zero. -/
theorem block_cost [Fintype W] {H : BipartiteGraph V} {G : BipartiteGraph W}
    (hard : HardToSeparate H t) (f : V ↪ W)
    (inner : ∀ e ∈ H, (f e.1, f e.2) ∈ G)
    (twins : ∀ w ∉ Set.range f, (w, w) ∈ G)
    (σ : Equiv.Perm W) (slot : Fin l → Option (W × W))
    (covers : ∀ e ∈ relabel σ G, ∃ i, slot i = some e)
    {g : BooleanFunction l} (cost : IsTest s g)
    (spec : (∀ x, g x = true ↔ HasPerfectMatching (decode slot x)) ∨
            (∀ x, g x = true ↔ allEven (decode slot x))) : t < l + s := by
  classical
  have hh := aligned σ (hard.embed f inner twins)
  let Φ := fun X : BipartiteGraph W => {i | ∃ e ∈ X, slot i = some e}
  have proj : IsProjection Φ := by
    intro i
    cases eq : slot i with
    | none => exact Or.inl ⟨False, fun X => by simp [Φ, eq]⟩
    | some e =>
      refine Or.inr ⟨e, fun X => ⟨?_, fun he => ⟨e, he, eq⟩⟩⟩
      rintro ⟨a, ha, h⟩
      rwa [Option.some.inj (eq.symm.trans h)]
  obtain ⟨C, correct, small⟩ := NegationTransfer.exists_monotone_of_isTest cost
  obtain ⟨D, size, accepts⟩ := (MonotoneCircuit.ofCircuit C id).exists_projection proj
  have evaluated (X : BipartiteGraph W) (sub : X ⊆ relabel σ G) :
      (D.Accepts X ↔ HasPerfectMatching X) ∨ (D.Accepts X ↔ allEven X) := by
    let vals : BitString l := fun i => decide (i ∈ Φ X)
    have eq : decode slot vals = X := by
      ext e
      constructor
      · rintro ⟨i, hi, hv⟩
        have mem : i ∈ Φ X := of_decide_eq_true hv
        obtain ⟨a, ha, hs⟩ := mem
        rwa [Option.some.inj (hi.symm.trans hs)]
      · intro h
        obtain ⟨i, hi⟩ := covers e (sub h)
        exact ⟨i, hi, decide_eq_true (show i ∈ Φ X from ⟨e, h, hi⟩)⟩
    rw [accepts, MonotoneCircuit.accepts_ofCircuit, correct]
    change (g vals = true ↔ _) ∨ (g vals = true ↔ _)
    exact spec.imp (fun h => by rw [h vals, eq]) (fun h => by rw [h vals, eq])
  have sep : D.Separates (relabel σ G) := by
    constructor
    · intro X sub perf
      have pm := perf.hasPerfectMatching
      exact (evaluated X sub).elim (fun h => h.mpr pm) (fun h => h.mpr (pm_even pm))
    · intro X sub surplus yes
      exact (evaluated X sub).elim (fun h => surplus.not_hasPerfectMatching (h.mp yes))
        (fun h => surplus_reject surplus (h.mp yes))
  have lb := hh D sep
  rw [size, MonotoneCircuit.size_ofCircuit] at lb
  exact lb.trans_le (Nat.add_le_add_left small l)

#print axioms pm_even
#print axioms surplus_reject
#print axioms aligned
#print axioms block_cost
end PrefixCheck
