import Petals

/-! A parity schedule on subdivided simple bipartite cores.
The free paths here are those *after* selecting zero or one logical
edge and fixing the other paths at its endpoints. The chosen word z
determines the branch, including the list of its adaptive masks. -/

namespace HallPaths

open Petals

variable {E I : Type}

def remain (p : E → I) (F : E → Prop) (cut : List I) (e : E) :=
  F e ∧ p e ∉ cut

/-- Each mask can charge at most one whole logical path. -/
theorem prunePaths (p : E → I) (F : E → Prop) (ms : List (List E)) :
    ∃ cut : List I, cut.length ≤ ms.length ∧
      ∀ s ∈ ms, NoLone (remain p F cut) s := by
  classical
  by_cases bad : ∃ s ∈ ms, ¬ NoLone F s
  · obtain ⟨s, hs, fail⟩ := bad
    unfold NoLone at fail
    simp only [Classical.not_forall, Classical.not_imp, not_exists, not_and] at fail
    obtain ⟨e, _, _, only⟩ := fail
    have shorter := List.length_erase_of_mem hs
    have pos := List.length_pos_of_mem hs
    obtain ⟨cut, bound, ok⟩ :=
      prunePaths p (fun f => F f ∧ p f ≠ p e) (ms.erase s)
    refine ⟨p e :: cut, by simp only [List.length_cons]; omega, ?_⟩
    intro t ht
    by_cases same : t = s
    · subst t
      intro f hf live
      have ne : f ≠ e := by
        intro eq
        subst f
        exact live.2 (by simp)
      exact False.elim (only f hf ne live.1)
    · have good := ok t ((List.mem_erase_of_ne same).mpr ht)
      simpa only [NoLone, remain, List.mem_cons, not_or, and_assoc] using good
  · refine ⟨[], Nat.zero_le _, ?_⟩
    intro s hs
    have ok := Classical.byContradiction (fun h => bad ⟨s, hs, h⟩)
    simpa [remain, NoLone] using ok
termination_by ms.length
decreasing_by omega

theorem twoLeft (ids cut : List I) (nd : ids.Nodup)
    (long : cut.length + 2 ≤ ids.length) :
    ∃ i ∈ ids, ∃ j ∈ ids, i ≠ j ∧ i ∉ cut ∧ j ∉ cut := by
  classical
  induction cut generalizing ids with
  | nil =>
    match ids with
    | [] => simp at long
    | [_] => simp at long
    | i :: j :: rest =>
      have ne : i ≠ j :=
        fun eq => (List.nodup_cons.mp nd).1 (by simp [eq])
      exact ⟨i, by simp, j, by simp, ne, by simp, by simp⟩
  | cons a cut ih =>
    simp only [List.length_cons] at long
    obtain ⟨i,hi,j,hj,ne,ni,nj⟩ :=
      ih (ids.erase a) (nd.erase a) (by rw [List.length_erase]; split <;> omega)
    refine ⟨i, List.mem_of_mem_erase hi, j, List.mem_of_mem_erase hj, ne, ?_, ?_⟩
    · have diff : i ≠ a := fun eq => nd.not_mem_erase (eq ▸ hi)
      simp [diff, ni]
    · have diff : j ≠ a := fun eq => nd.not_mem_erase (eq ▸ hj)
      simp [diff, nj]

def One (x : E → Bool) (s : List E) :=
  ∃ e ∈ s, x e = true ∧ ∀ f ∈ s, f ≠ e → x f = false

def OneSupport (z : E → Bool) (F : E → Prop) (s : List E) :=
  (∃ x, One x s ∧ ∀ g, Allowed z F g (x g)) ∧
  ∀ e ∈ s, ∀ v, Allowed z F e v →
    ∃ x, x e = v ∧ One x s ∧ ∀ g, Allowed z F g (x g)

def ZeroFixed (z : E → Bool) (F : E → Prop) (s : List E) :=
  ∀ e ∈ s, ¬F e → z e = false

theorem fixedSupport {z : E → Bool} {F : E → Prop} {s : List E}
    (one : One z s) (closed : ∀ e ∈ s, ¬F e) : OneSupport z F s := by
  have legal : ∀ e, Allowed z F e (z e) := fun _ => .inr rfl
  refine ⟨⟨z, one, legal⟩, ?_⟩
  intro e he v hv
  exact ⟨z, (hv.resolve_left (closed e he)).symm, one, legal⟩

theorem freeSupport {z : E → Bool} {F : E → Prop} {s : List E}
    (zero : ZeroFixed z F s) {a b : E} (ha : a ∈ s) (hb : b ∈ s)
    (ne : a ≠ b) (fa : F a) (fb : F b) : OneSupport z F s := by
  classical
  let pick := fun (i e : E) => if F e then decide (e = i) else z e
  have legal : ∀ i e, Allowed z F e (pick i e) := by
    intro i e
    by_cases h : F e
    · exact .inl h
    · exact .inr (if_neg h)
  have off : ∀ i, ∀ e ∈ s, e ≠ i → pick i e = false := by
    intro i e he diff
    by_cases h : F e
    · simp [pick, h, diff]
    · simp [pick, h, zero e he h]
  have good : ∀ i ∈ s, F i → One (pick i) s := by
    intro i hi fi
    exact ⟨i, hi, by simp [pick, fi], off i⟩
  refine ⟨⟨pick a, good a ha fa, legal a⟩, ?_⟩
  intro e he v hv
  cases v with
  | false =>
    by_cases eq : e = a
    · subst e; exact ⟨pick b, off b a ha ne, good b hb fb, legal b⟩
    · exact ⟨pick a, off a e he eq, good a ha fa, legal a⟩
  | true =>
    have fe : F e := by
      apply Classical.byContradiction
      intro h
      have opp := (hv.resolve_left h).trans (zero e he h)
      contradiction
    exact ⟨pick e, by simp [pick, fe], good e he fe, legal e⟩

/-- Three kinds of vertex after fixing paths at the chosen endpoints.
All scopes refer to distinct edge positions in the application. -/
inductive Vertex (p : E → I) (z : E → Bool) (F : E → Prop)
    (k : Nat) (s : List E) : Prop where
  | closed (one : One z s) (frozen : ∀ e ∈ s, ¬F e)
  | inner (one : One z s) (zero : ZeroFixed z F s)
      (a b : E) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
      (fa : F a) (fb : F b)
      (same : ∀ e ∈ s, F e → p e = p a)
  | outer (zero : ∀ e ∈ s, z e = false)
      (ids : List I) (nd : ids.Nodup) (large : k + 2 ≤ ids.length)
      (witness : ∀ i ∈ ids, ∃ e ∈ s, F e ∧ p e = i)

theorem afterCut {p : E → I} {z : E → Bool} {F : E → Prop}
    {k : Nat} {s : List E} (v : Vertex p z F k s)
    (cut : List I) (short : cut.length ≤ k) :
    OneSupport z (remain p F cut) s := by
  classical
  cases v with
  | closed one frozen =>
    exact fixedSupport one (fun e he h => frozen e he h.1)
  | inner one zero a b ha hb ne fa fb same =>
    by_cases lost : p a ∈ cut
    · apply fixedSupport one
      intro e he live
      exact live.2 ((same e he live.1).symm ▸ lost)
    · have live : ∀ e ∈ s, F e → remain p F cut e := by
        intro e he fe
        exact ⟨fe, by rwa [same e he fe]⟩
      apply freeSupport _ ha hb ne (live a ha fa) (live b hb fb)
      exact fun e he h => zero e he (fun fe => h (live e he fe))
  | outer zero ids nd large witness =>
    obtain ⟨i, hi, j, hj, diff, left, right⟩ := twoLeft ids cut nd (by omega)
    obtain ⟨a,ha,fa,pa⟩ := witness i hi
    obtain ⟨b,hb,fb,pb⟩ := witness j hj
    have ne : a ≠ b := by
      intro eq
      subst b
      exact diff (pa.symm.trans pb)
    exact freeSupport (fun e he _ => zero e he) ha hb ne
      ⟨fa, by rwa [pa]⟩ ⟨fb, by rwa [pb]⟩

/-- All local tuples exist simultaneously as supports on *one family
    of domains*. They need not agree on a global matching. -/
theorem branch [DecidableEq E] (p : E → I) (z : E → Bool) (F : E → Prop)
    (k : Nat) (vs ms : List (List E))
    (vertices : ∀ s ∈ vs, Vertex p z F k s)
    (masks : ∀ s ∈ ms, s.Nodup)
    (budget : ms.length ≤ k) :
    ∃ U : E → Prop, (∀ e, U e → F e) ∧
      (∀ e, Allowed z U e (z e)) ∧
      (∀ s ∈ vs, OneSupport z U s) ∧
      (∀ s ∈ ms, Supports z U s (parity z s)) := by
  obtain ⟨cut, bound, ok⟩ := prunePaths p F ms
  exact ⟨remain p F cut, fun _ live => live.1, fun _ => .inr rfl,
    fun s hs => afterCut (vertices s hs) cut (Nat.le_trans bound budget),
    fun s hs => localSupport (masks s hs) (ok s hs) (fun _ => rfl)⟩

/-- For each requested permission the graph supplies a suitable baseline
word and residual free paths. The branch may be any function of that
word subject to the list bound. Even this stronger choice leaves some
supported subdomains realizing the permission. -/
theorem retained [DecidableEq E] (p : E → I) (D : E → Bool → Prop)
    (k : Nat) (vs : List (List E)) (trace : (E → Bool) → List (List E))
    (masks : ∀ z, ∀ s ∈ trace z, s.Nodup)
    (budget : ∀ z, (trace z).length ≤ k)
    (realize : ∀ e v, D e v → ∃ (z : E → Bool) (F : E → Prop),
      z e = v ∧ (∀ g b, Allowed z F g b → D g b) ∧
      (∀ s ∈ vs, Vertex p z F k s)) :
    ∀ e v, D e v → ∃ (z : E → Bool) (U : E → Prop),
      Allowed z U e v ∧ (∀ g b, Allowed z U g b → D g b) ∧
      (∀ s ∈ vs, OneSupport z U s) ∧
      (∀ s ∈ trace z, Supports z U s (parity z s)) := by
  intro e v legal
  obtain ⟨z, F, value, sub, data⟩ := realize e v legal
  obtain ⟨U, inc, keep, localV, localM⟩ :=
    branch p z F k vs (trace z) data (masks z) (budget z)
  refine ⟨z, U, value ▸ keep e, ?_, localV, localM⟩
  exact fun g b h => sub g b (Or.imp (inc g) id h)

end HallPaths

#print axioms HallPaths.prunePaths
#print axioms HallPaths.twoLeft
#print axioms HallPaths.freeSupport
#print axioms HallPaths.afterCut
#print axioms HallPaths.branch
#print axioms HallPaths.retained
