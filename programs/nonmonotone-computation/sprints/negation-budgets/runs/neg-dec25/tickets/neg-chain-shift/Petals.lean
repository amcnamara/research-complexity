import Std

/-! Each free position belongs to a petal. Delete a whole petal when
    one mask sees only one free position. Even adaptive masks give a
    fixed list on the branch dictated by any chosen word. -/

namespace Petals

variable {E I : Type}

def Free (owner : E → I) (a b : List I) (e : E) :=
  owner e ∈ a ∨ owner e ∈ b

def NoLone (F : E → Prop) (s : List E) :=
  ∀ e ∈ s, F e → ∃ f ∈ s, f ≠ e ∧ F f

/-- Leave a nonempty group of petals on each side. The input lists need
    not be disjoint, so long as each side has no repeated identifiers. -/
theorem prune (owner : E → I) (ms : List (List E)) (a b : List I)
    (da : a.Nodup) (db : b.Nodup)
    (ca : ms.length < a.length) (cb : ms.length < b.length) :
    ∃ u v, u ⊆ a ∧ v ⊆ b ∧ u ≠ [] ∧ v ≠ [] ∧
      ∀ s ∈ ms, NoLone (Free owner u v) s := by
  classical
  by_cases stuck : ∃ s ∈ ms, ¬ NoLone (Free owner a b) s
  · obtain ⟨s, hs, fail⟩ := stuck
    unfold NoLone at fail
    simp only [Classical.not_forall, Classical.not_imp, not_exists, not_and] at fail
    obtain ⟨e, he, _, lone⟩ := fail
    have shorter : (ms.erase s).length = ms.length - 1 :=
      List.length_erase_of_mem hs
    have nonzero : 0 < ms.length := List.length_pos_of_mem hs
    obtain ⟨u, v, hu, hv, nu, nv, ok⟩ := prune owner (ms.erase s)
      (a.erase (owner e)) (b.erase (owner e)) (da.erase _) (db.erase _)
      (by rw [shorter, List.length_erase]; split <;> omega)
      (by rw [shorter, List.length_erase]; split <;> omega)
    refine ⟨u, v, List.Subset.trans hu List.erase_subset,
      List.Subset.trans hv List.erase_subset, nu, nv, ?_⟩
    intro t ht
    by_cases same : t = s
    · subst t
      intro f hf live
      have ne : f ≠ e := by
        intro eq
        subst f
        rcases live with h|h
        · exact da.not_mem_erase (hu h)
        · exact db.not_mem_erase (hv h)
      exfalso
      apply lone f hf ne
      exact Or.imp (fun h => List.mem_of_mem_erase (hu h))
        (fun h => List.mem_of_mem_erase (hv h)) live
    · exact ok t ((List.mem_erase_of_ne same).mpr ht)
  · refine ⟨a, b, fun _ h => h, fun _ h => h, ?_, ?_, ?_⟩
    · intro eq; simp [eq] at ca
    · intro eq; simp [eq] at cb
    · exact fun s hs => Classical.byContradiction fun bad => stuck ⟨s,hs,bad⟩
termination_by ms.length
decreasing_by omega

def parity (x : E → Bool) : List E → Bool
  | [] => false
  | e :: s => (x e) ^^ parity x s

theorem congruent {x y : E → Bool} {s : List E} (h : ∀ e ∈ s, x e = y e) :
    parity x s = parity y s := by
  induction s with
  | nil => rfl
  | cons a t ih =>
    rw [parity, parity, h a (by simp), ih (fun e he => h e (List.mem_cons_of_mem a he))]

variable [DecidableEq E]

def change (x : E → Bool) (e : E) (b : Bool) (f : E) : Bool :=
  if f = e then b else x f

theorem toggled {s : List E} (x : E → Bool) {e : E}
    (nd : s.Nodup) (he : e ∈ s) :
    parity (change x e (!x e)) s = !parity x s := by
  induction s with
  | nil => contradiction
  | cons a t ih =>
    obtain ⟨out, rest⟩ := List.nodup_cons.mp nd
    rw [parity, parity]
    by_cases h : a = e
    · subst a
      have eq : parity (change x e (!x e)) t = parity x t :=
        congruent (fun f hf => if_neg (fun (h : f = e) => out (h ▸ hf)))
      rw [eq, show change x e (!x e) e = !x e from if_pos rfl]
      cases x e <;> cases parity x t <;> rfl
    · rw [ih rest ((List.mem_cons.mp he).resolve_left (Ne.symm h)),
        show change x e (!x e) a = x a from if_neg h]
      cases x a <;> cases parity x t <;> rfl

def Allowed (z : E → Bool) (F : E → Prop) (e : E) (b : Bool) :=
  F e ∨ b = z e

def Supports (z : E → Bool) (F : E → Prop) (s : List E) (rhs : Bool) :=
  (∃ x, parity x s = rhs ∧ ∀ g, Allowed z F g (x g)) ∧
  ∀ e ∈ s, ∀ b, Allowed z F e b →
    ∃ x, x e = b ∧ parity x s = rhs ∧ ∀ g, Allowed z F g (x g)

/-- A parity row with no singleton free position has full support,
    provided that a row with no free positions already has the right bit. -/
theorem localSupport {z : E → Bool} {F : E → Prop} {s : List E} {rhs : Bool}
    (nd : s.Nodup) (two : NoLone F s)
    (zero : (∀ e ∈ s, ¬F e) → parity z s = rhs) :
    Supports z F s rhs := by
  have site : ∀ e ∈ s, ∀ b, Allowed z F e b →
      ∃ x, x e = b ∧ parity x s = rhs ∧ ∀ g, Allowed z F g (x g) := by
    intro e he b hb
    let y := change z e b
    have fix : y e = b := if_pos rfl
    have legal : ∀ g, Allowed z F g (y g) := by
      intro g
      by_cases h : g = e
      · subst g; rw [fix]; exact hb
      · exact .inr (if_neg h)
    by_cases right : parity y s = rhs
    · exact ⟨y, fix, right, legal⟩
    have alt : ∃ f ∈ s, f ≠ e ∧ F f := by
      by_cases live : F e
      · exact two e he live
      apply Classical.byContradiction
      intro fail
      apply right
      have eq : y = z := by
        funext g
        by_cases h : g = e
        · subst g; exact fix.trans (hb.resolve_left live)
        · exact if_neg h
      rw [eq]
      exact zero fun g hg openG => fail ⟨g,hg,fun h => live (h ▸ openG),openG⟩
    obtain ⟨f,hf,ne,openF⟩ := alt
    refine ⟨change y f (!y f), ?_, ?_, ?_⟩
    · exact (show change y f (!y f) e = y e from if_neg (Ne.symm ne)).trans fix
    · rw [toggled y nd hf]
      cases p : parity y s <;> cases rhs <;> simp_all
    · intro g
      by_cases h : g = f
      · subst g; exact .inl openF
      · rw [show change y f (!y f) g = y g from if_neg h]; exact legal g
  refine ⟨?_, site⟩
  by_cases empty : s = []
  · exact ⟨z, zero (by simp [empty]), fun _ => .inr rfl⟩
  obtain ⟨e, he⟩ := List.exists_mem_of_ne_nil s empty
  obtain ⟨x, _, p, good⟩ := site e he (z e) (.inr rfl)
  exact ⟨x, p, good⟩

/-- Take the list of masks along the path answered by z. For any two
    remaining nonempty sublists, the graph application supplies (i) no
    singleton at a vertex, (ii) a free incident edge at every defect.
    The surviving domains still include the values of z everywhere. -/
theorem survives (owner : E → I) (a b : List I) (vertices ms : List (List E))
    (z : E → Bool) (da : a.Nodup) (db : b.Nodup)
    (ca : ms.length < a.length) (cb : ms.length < b.length)
    (sv : ∀ s ∈ vertices, s.Nodup) (sm : ∀ s ∈ ms, s.Nodup)
    (graph : ∀ u v, u ⊆ a → v ⊆ b → u ≠ [] → v ≠ [] →
      ∀ s ∈ vertices, NoLone (Free owner u v) s ∧
        (parity z s ≠ true → ∃ e ∈ s, Free owner u v e)) :
    ∃ F : E → Prop, (∀ e, F e → Free owner a b e) ∧
      (∀ e, Allowed z F e (z e)) ∧
      (∀ s ∈ vertices, Supports z F s true) ∧
      (∀ s ∈ ms, Supports z F s (parity z s)) := by
  obtain ⟨u,v,hu,hv,nu,nv,ok⟩ := prune owner ms a b da db ca cb
  refine ⟨Free owner u v, fun _ h => Or.imp (fun e => hu e) (fun e => hv e) h,
    fun _ => .inr rfl, ?_, ?_⟩
  · intro s hs
    obtain ⟨two, hit⟩ := graph u v hu hv nu nv s hs
    apply localSupport (sv s hs) two
    intro none
    apply Classical.byContradiction
    intro wrong
    obtain ⟨e,he,live⟩ := hit wrong
    exact none e he live
  · exact fun s hs => localSupport (sm s hs) (ok s hs) (fun _ => rfl)

end Petals

#print axioms Petals.prune
#print axioms Petals.localSupport

#print axioms Petals.survives
