import Std

namespace TwoBanks

variable {W : Type} {q : Nat}

abbrev Path (q : Nat) := Fin q → Bool

def firstChange (z y : Path q) (i : Fin q) : Prop :=
  y i ≠ z i ∧ ∀ j, j < i → y j = z j

theorem uniqueChange {z y : Path q} {i j : Fin q}
    (a : firstChange z y i) (b : firstChange z y j) : i = j := by
  have h : ¬ i < j := fun lt => a.1 (b.2 i lt)
  have k : ¬ j < i := fun lt => b.1 (a.2 j lt)
  omega

theorem countByInjection {X Y : Type} (l : List X) (r : List Y) (f : X → Y)
    (nd : l.Nodup) (mem : ∀ x ∈ l, f x ∈ r)
    (inj : ∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y) :
    l.length ≤ r.length := by
  classical
  induction l generalizing r with
  | nil => simp
  | cons a l ih =>
    obtain ⟨off, tail⟩ := List.nodup_cons.mp nd
    have yes := mem a (List.mem_cons_self ..)
    have into : ∀ x ∈ l, f x ∈ r.erase (f a) := by
      intro x hx
      have here := List.mem_cons_of_mem a hx
      have neq : f x ≠ f a := by
        intro eq
        have xa := inj x here a (List.mem_cons_self ..) eq
        exact off (xa ▸ hx)
      exact (List.mem_erase_of_ne neq).mpr (mem x here)
    have shorter := ih (r.erase (f a)) tail into
      (fun _ hx _ hy => inj _ (List.mem_cons_of_mem a hx) _ (List.mem_cons_of_mem a hy))
    rw [List.length_erase_of_mem yes] at shorter
    have positive := List.length_pos_of_mem yes
    rw [List.length_cons]
    omega

-- Fix the other two input words. Each label string determines the list.
def places (leaves : List (Path q)) (guesses : Path q → List W) :=
  leaves.flatMap fun y => (guesses y).map fun x => (y, x)

theorem capacity (leaves : List (Path q)) (guesses : Path q → List W) (L : Nat)
    (bound : ∀ y, (guesses y).length ≤ L) :
    (places leaves guesses).length ≤ leaves.length * L := by
  unfold places
  induction leaves with
  | nil => simp
  | cons y ys ih =>
    simp only [List.flatMap_cons, List.length_append, List.length_map,
      List.length_cons, Nat.succ_mul]
    have hy := bound y
    omega

theorem packing (purePath : W → Path q) (changed : W × Fin q → Path q)
    (events : List (W × Fin q)) (nd : events.Nodup)
    (leaves : List (Path q)) (guesses : Path q → List W) (L : Nat)
    (bound : ∀ y, (guesses y).length ≤ L)
    (back : ∀ e ∈ events, firstChange (purePath e.1) (changed e) e.2)
    (found : ∀ e ∈ events, changed e ∈ leaves ∧ e.1 ∈ guesses (changed e)) :
    events.length ≤ leaves.length * L := by
  refine Nat.le_trans ?_ (capacity leaves guesses L bound)
  refine countByInjection events (places leaves guesses) (fun e => (changed e,e.1)) nd ?_ ?_
  · intro e he
    obtain ⟨mem,hit⟩ := found e he
    exact List.mem_flatMap.mpr ⟨changed e,mem,List.mem_map.mpr ⟨e.1,hit,rfl⟩⟩
  · intro e he f hf eq
    have same : changed e = changed f := congrArg Prod.fst eq
    have word : e.1 = f.1 := congrArg Prod.snd eq
    have b := back e he
    rw [word,same] at b
    exact Prod.ext word (uniqueChange b (back f hf))

-- Each replay obligation is supported by A, or by both helpers.
-- If either helper is missed we only have to replace the other one.
theorem replaceHelper {Q : Type} (b c : W) (pb pc : W → Prop)
    (hb hc : W → Prop) (a : Q → Prop) (B C : Q → W → Prop)
    (paid : pb b ∧ pc c) (support : ∀ i, a i ∨ (B i b ∧ C i c))
    (spareB : ∃ w, pb w ∧ ¬ hb w) (spareC : ∃ w, pc w ∧ ¬ hc w)
    (miss : ¬ hb b ∨ ¬ hc c) :
    ∃ b' c', pb b' ∧ pc c' ∧ ¬ hb b' ∧ ¬ hc c' ∧
      ∀ i, a i ∨ B i b' ∨ C i c' := by
  rcases miss with notB | notC
  · obtain ⟨w, pw, hw⟩ := spareC
    refine ⟨b,w,paid.1,pw,notB,hw,?_⟩
    intro i
    exact (support i).imp_right (fun h => Or.inl h.1)
  · obtain ⟨w, pw, hw⟩ := spareB
    refine ⟨w,c,pw,paid.2,hw,notC,?_⟩
    intro i
    exact (support i).imp_right (fun h => Or.inr h.2)

#print axioms uniqueChange
#print axioms packing
#print axioms replaceHelper

end TwoBanks
