import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Nat.Find

/- Actual maps need not be permutations. Paths count only mutual edges. -/
namespace Restarts
structure Graph (V : Type) where
  S : V → V
  P : V → V
  s : V
  ps : P s = s
  starts : S s ≠ s
  good : P (S s) = s

namespace Graph
variable {V : Type} (G : Graph V)

def Height (u : V) (h : ℕ) : Prop :=
  (G.P^[h]) u = G.s ∧ ∀ k, k < h → (G.P^[k]) u ≠ G.s

def Out (u : V) := G.P (G.S u) = u
def In (u : V) := G.S (G.P u) = u
def Sink (u : V) := u ≠ G.s ∧ G.In u ∧ ¬G.Out u
def Anchor (u : V) (h : ℕ) := G.Height u h ∧ (u = G.s ∨ G.In u)

def Prefix (u : V) (t : ℕ) : Prop := ∀ i, i < t → G.Out ((G.S^[i]) u)
def Break (u : V) (t : ℕ) := G.Prefix u t ∧ ¬G.Out ((G.S^[t]) u)

def Test (u : V) (i : ℕ) : Prop :=
  (G.P^[i]) ((G.S^[i]) u) = u ∧
  (∀ k, k < i → (G.P^[k]) ((G.S^[i]) u) ≠ u) ∧
  (i = 0 ∨ G.P ((G.S^[i]) u) = (G.S^[i-1]) u)

variable {u : V} {h g i j t : ℕ}

theorem start : G.Anchor G.s 0 := ⟨⟨rfl, fun k hk => by omega⟩, .inl rfl⟩

theorem unique_height (a : G.Height u h) (b : G.Height u g) : h = g := by
  rcases lt_trichotomy h g with e|e|e
  · exact (b.2 _ e a.1).elim
  · exact e
  · exact (a.2 _ e b.1).elim

theorem along (a : G.Anchor u h) (out : G.Out u) : G.Anchor (G.S u) (h+1) := by
  unfold Out at out
  have nz : G.S u ≠ G.s := by
    intro eq
    have eq' : u = G.s := out.symm.trans ((congrArg G.P eq).trans G.ps)
    exact G.starts ((congrArg G.S eq').symm.trans eq)
  refine ⟨⟨?_, ?_⟩, .inr ?_⟩
  · rw [Function.iterate_succ_apply, out]
    exact a.1.1
  · rintro (_|k) hk
    · exact nz
    · rw [Function.iterate_succ_apply, out]
      exact a.1.2 k (by omega)
  · unfold In
    rw [out]

theorem walk (a : G.Anchor u h) (valid : G.Prefix u i) :
    G.Anchor ((G.S^[i]) u) (h+i) := by
  induction i with
  | zero => exact a
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    exact G.along (ih fun j hj => valid _ (by omega)) (valid _ (by omega))

theorem reverse_prefix (valid : G.Prefix u i) (le : j ≤ i) :
    (G.P^[j]) ((G.S^[i]) u) = (G.S^[i-j]) u := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply', ih (by omega)]
    have out := valid (i-(j+1)) (by omega)
    rw [show i-j = (i-(j+1))+1 by omega, Function.iterate_succ_apply']
    exact out

theorem passes (a : G.Anchor u h) (valid : G.Prefix u i) : G.Test u i := by
  refine ⟨by simpa using G.reverse_prefix valid (le_refl i), ?_, ?_⟩
  · intro k hk
    rw [G.reverse_prefix valid hk.le]
    intro eq
    have far := (G.walk a (i := i-k) (fun j hj => valid _ (by omega))).1
    rw [eq] at far
    have := G.unique_height far a.1
    omega
  · by_cases e : i = 0
    · exact .inl e
    · exact .inr (G.reverse_prefix valid (j := 1) (by omega))

theorem accepted (a : G.Anchor u h) (pass : G.Test u i) :
    G.Anchor ((G.S^[i]) u) (h+i) := by
  let v := (G.S^[i]) u
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rw [Function.iterate_add_apply, pass.1]
    exact a.1.1
  · intro k hk eq
    by_cases le : i ≤ k
    · apply a.1.2 (k-i) (by omega)
      rw [show k = (k-i)+i by omega, Function.iterate_add_apply, pass.1] at eq
      exact eq
    · have fixed (d : ℕ) : (G.P^[d]) G.s = G.s := by
        induction d with
        | zero => rfl
        | succ d ih => rw [Function.iterate_succ_apply', ih, G.ps]
      have us : u = G.s := by
        calc
          u = (G.P^[i]) v := pass.1.symm
          _ = (G.P^[i-k+k]) v := by rw [Nat.sub_add_cancel (by omega : k ≤ i)]
          _ = G.s := by rw [Function.iterate_add_apply]; exact (congrArg (G.P^[i-k]) eq).trans (fixed _)
      exact pass.2.1 k (by omega) (eq.trans us.symm)
  · rcases pass.2.2 with rfl|edge
    · exact a.2
    · by_cases hi : i = 0
      · subst i
        exact a.2
      right
      unfold In
      rw [edge, ← Function.iterate_succ_apply' G.S (i-1) u, show (i-1).succ = i by omega]

theorem charges_sink (a : G.Anchor u h) (br : G.Break u t) :
    G.Sink ((G.S^[t]) u) ∧ G.Height ((G.S^[t]) u) (h+t) := by
  obtain ⟨height, endpt⟩ := G.walk a br.1
  have nz : (G.S^[t]) u ≠ G.s := fun e => br.2 (e.symm ▸ (show G.Out G.s from G.good))
  exact ⟨⟨nz, endpt.resolve_left nz, br.2⟩, height⟩

theorem breaks [Fintype V] (a : G.Anchor u h) : ∃ t < Fintype.card V, G.Break u t := by
  classical
  have ex : ∃ k, k < Fintype.card V ∧ ¬G.Out ((G.S^[k]) u) := by
    by_contra! all
    let f (r : Fin (Fintype.card V + 1)) := (G.S^[r.val]) u
    have ht (r) : G.Height (f r) (h+r.val) :=
      (G.walk a (i := r.val) (fun i hi => all i (by omega))).1
    have inj : Function.Injective f := by
      intro j k eq
      have hj := ht j
      rw [eq] at hj
      exact Fin.ext (Nat.add_left_cancel (G.unique_height hj (ht k)))
    have := Fintype.card_le_of_injective f inj
    rw [Fintype.card_fin] at this
    omega
  obtain ⟨lt, bad⟩ := Nat.find_spec ex
  refine ⟨Nat.find ex, lt, ?_, bad⟩
  intro i hi
  exact Classical.byContradiction fun no => Nat.find_min ex hi ⟨by omega, no⟩

/-- Include the sink charged by the final round even when a different
    endpoint was verified. The trace contains no guessed vertices. -/
inductive Trace : V → ℕ → List V → Prop
  | finish {v : V} {d k : ℕ} (a : G.Anchor v d) (br : G.Break v k) :
      Trace v d [(G.S^[k]) v]
  | restart {v : V} {d k l : ℕ} {xs : List V} (a : G.Anchor v d)
      (br : G.Break v k) (late : k < l) (pass : G.Test v l)
      (tail : Trace ((G.S^[l]) v) (d+l) xs) : Trace v d (((G.S^[k]) v)::xs)

theorem distinct {xs : List V} (tr : G.Trace u h xs) :
    xs.Nodup ∧ ∀ x ∈ xs, G.Sink x ∧ ∃ e, h ≤ e ∧ G.Height x e := by
  induction tr with
  | @finish v d k a br =>
    obtain ⟨sink, ht⟩ := G.charges_sink a br
    refine ⟨by simp, ?_⟩
    intro x hx
    rw [List.mem_singleton.mp hx]
    exact ⟨sink, _, Nat.le_add_right _ _, ht⟩
  | @restart v d k l xs a br late _ _ ih =>
    obtain ⟨sink, ht⟩ := G.charges_sink a br
    constructor
    · refine List.nodup_cons.mpr ⟨?_, ih.1⟩
      intro mem
      obtain ⟨e, ge, he⟩ := (ih.2 _ mem).2
      have := G.unique_height ht he
      omega
    · intro x hx
      rcases List.mem_cons.mp hx with rfl|mem
      · exact ⟨sink, _, Nat.le_add_right _ _, ht⟩
      · obtain ⟨s, e, ge, he⟩ := ih.2 _ mem
        exact ⟨s, e, by omega, he⟩

theorem bound [Fintype V] [DecidablePred G.Sink] {xs : List V} (tr : G.Trace u h xs) :
    xs.length ≤ (Finset.univ.filter G.Sink).card := by
  classical
  obtain ⟨nd, all⟩ := G.distinct tr
  rw [← List.toFinset_card_of_nodup nd]
  exact Finset.card_le_card (fun v hv =>
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, (all v (List.mem_toFinset.mp hv)).1⟩)

/-- With only one sink, even arbitrary vertex names off the path do
    not give a late positive tested by both conditions. -/
theorem exact_test [Fintype V] (single : ∀ v w, G.Sink v → G.Sink w → v = w)
    (a : G.Anchor u h) (br : G.Break u t) : G.Test u i ↔ i ≤ t := by
  constructor
  · intro pass
    obtain ⟨k, _, next⟩ := G.breaks (G.accepted a pass)
    obtain ⟨sv, hv⟩ := G.charges_sink a br
    obtain ⟨sw, hw⟩ := G.charges_sink (G.accepted a pass) next
    rw [single _ _ sv sw] at hv
    have := G.unique_height hv hw
    omega
  · intro le
    exact G.passes a fun j hj => br.1 j (by omega)

#print axioms start
#print axioms exact_test
#print axioms reverse_prefix
#print axioms passes
#print axioms accepted
#print axioms charges_sink
#print axioms breaks
#print axioms distinct
#print axioms bound
end Graph
end Restarts
