import Std

/- A cut proof that computing the skip bits on cyclic edges only gives
   the same answer. No bound on the length of a cycle is assumed. -/
namespace SkipSupport

variable {E V : Type} (u v : E → V) (order : E → Nat)

/-- No vertex cut separating a and b avoids every edge of G. -/
def linked (G : E → Prop) (a b : V) : Prop :=
  ∀ f : V → Prop, (∀ i, G i → (f (u i) ↔ f (v i))) → (f a ↔ f b)

def remove (G : E → Prop) (i : E) : E → Prop := fun j => G j ∧ j ≠ i

def cyclic (G : E → Prop) (i : E) : Prop :=
  G i ∧ linked u v (remove G i) (u i) (v i)

def skip (G : E → Prop) (e : E) : Prop :=
  G e ∧ linked u v (fun j => G j ∧ order j < order e) (u e) (v e)

theorem lift_link {H G : E → Prop} {a b : V}
    (sub : ∀ i, H i → G i) (p : linked u v H a b) :
    linked u v G a b := fun f h => p f (fun i hi => h i (sub i hi))

private theorem pair_flip {a b c d : Prop} (ab : ¬ (a ↔ b)) (cd : ¬ (c ↔ d)) :
    (a ↔ c) ↔ (b ↔ d) := by
  by_cases ha : a <;> by_cases hc : c <;> simp_all

private theorem cancel {a b c d : Prop} (h : (a ↔ c) ↔ (b ↔ d)) (cd : c ↔ d) :
    a ↔ b := by
  rw [cd] at h
  by_cases hd : d <;> by_cases ha : a <;> simp_all

/-- Even a connecting walk in H that traverses a bridge of G twice
    can be discarded in favor of a connection avoiding that bridge. -/
theorem drop_bridge {G H : E → Prop} {e i : E}
    (sub : ∀ j, H j → G j) (he : G e) (different : e ≠ i)
    (bridge : ¬ cyclic u v G i) (path : linked u v H (u e) (v e)) :
    linked u v (remove H i) (u e) (v e) := by
  intro f hf
  by_cases agrees : f (u i) ↔ f (v i)
  · apply path f
    intro j hj
    by_cases eq : j = i
    · exact eq.symm ▸ agrees
    · exact hf j ⟨hj, eq⟩
  by_cases present : H i
  · have witness : ∃ g : V → Prop,
        (∀ j, remove G i j → (g (u j) ↔ g (v j))) ∧ ¬ (g (u i) ↔ g (v i)) := by
      apply Classical.byContradiction
      intro no
      apply bridge
      refine ⟨sub i present, ?_⟩
      intro g hg
      exact Classical.byContradiction fun split => no ⟨g, hg, split⟩
    obtain ⟨g, hg, split⟩ := witness
    -- Replacing f by its agreement with g cancels the crossing at i.
    have patched : (f (u e) ↔ g (u e)) ↔ (f (v e) ↔ g (v e)) := by
      apply path (fun a => f a ↔ g a)
      intro j hj
      by_cases eq : j = i
      · subst j
        exact pair_flip agrees split
      · exact iff_congr (hf j ⟨hj, eq⟩) (hg j ⟨sub j hj, eq⟩)
    have same := hg e ⟨he, different⟩
    exact cancel patched same
  · exact path f (fun j hj => hf j ⟨hj, fun eq => present (eq ▸ hj)⟩)

/-- In a finite edge universe the skip signal is already true on the
    subgraph consisting of all present edges with a bypass. -/
theorem support (edges : List E) (covers : ∀ i, i ∈ edges)
    (G : E → Prop) (e : E) :
    skip u v order (cyclic u v G) e ↔ skip u v order G e := by
  constructor
  · rintro ⟨he, path⟩
    exact ⟨he.1, lift_link u v (fun i h => ⟨h.1.1, h.2⟩) path⟩
  rintro ⟨he, path⟩
  let H := fun j => G j ∧ order j < order e
  have ce : cyclic u v G e := by
    refine ⟨he, lift_link u v (H := H) ?_ path⟩
    intro i hi
    exact ⟨hi.1, fun eq => Nat.lt_irrefl _ (eq ▸ hi.2)⟩
  let kept := fun (xs : List E) j => H j ∧ (j ∈ xs → cyclic u v G j)
  have step (xs : List E) : linked u v (kept xs) (u e) (v e) := by
    induction xs with
    | nil => exact lift_link u v (H := H) (fun j hj => ⟨hj, by simp⟩) path
    | cons i xs ih =>
      by_cases live : cyclic u v G i
      · apply lift_link u v _ ih
        intro j hj
        refine ⟨hj.1, ?_⟩
        intro inList
        rcases List.mem_cons.mp inList with eq | rest
        · exact eq.symm ▸ live
        · exact hj.2 rest
      · have diff : e ≠ i := fun eq => live (eq ▸ ce)
        have smaller := drop_bridge u v (H := kept xs) (fun j h => h.1.1) he diff live ih
        apply lift_link u v _ smaller
        intro j hj
        exact ⟨hj.1.1, fun h => hj.1.2 ((List.mem_cons.mp h).resolve_left hj.2)⟩
  exact ⟨ce, lift_link u v (H := kept edges)
    (fun j hj => ⟨hj.2 (covers j), hj.1.2⟩) (step edges)⟩

#print axioms drop_bridge
#print axioms support
end SkipSupport
