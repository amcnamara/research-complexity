import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.LowerBound
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.BlowUp

/-! The host enumerates word lengths and state counts, never a hard permutation
table. Compare the pre-split step of HostBlocks.common_blueprint. -/

open Cslib.CryptoNotes.MonotoneMatching

namespace UniversalBlock

/-- The ninth letter is the identity. -/
def Words (h : ℕ) := {w : List (Option Generator) // w.length = h}

def readWord {h : ℕ} (w : Words h) : List Generator :=
  w.val.filterMap id

theorem pad (h : ℕ) (w : List Generator) (hw : w.length ≤ h) :
    ∃ a : Words h, readWord a = w := by
  let a : Words h := ⟨w.map some ++ List.replicate (h - w.length) none, by simp; omega⟩
  refine ⟨a, ?_⟩
  have del (n : ℕ) : (List.replicate n (none : Option Generator)).filterMap id = [] := by
    induction n with
    | zero => rfl
    | succ n _ => simp [List.replicate_succ]
  have keep : (w.map some).filterMap id = w := by
    simp
  unfold readWord
  dsimp only [a]
  rw [List.filterMap_append, del, keep, List.append_nil]

/-- Label the states with residues. One color per word and residue shift. -/
def colors {T : Type} {s h d : ℕ} (q : ℕ) (lab : T ≃ ZMod s)
    (enum : Fin (d+1) ≃ Words h × ZMod s) (j : Fin (d+1)) :
    Equiv.Perm (Torus q × T) :=
  (walk q (readWord (enum j).1)).prodCongr
    ((lab.trans (Equiv.addRight (enum j).2)).trans lab.symm)

theorem covers (B : Blueprint) {h s d : ℕ} (q : ℕ)
    (long : ∀ c, (B.word c).length ≤ h)
    (lab : B.T ≃ ZMod s) (enum : Fin (d+1) ≃ Words h × ZMod s) :
    unionOfPerms (B.perms q) ⊆ unionOfPerms (colors q lab enum) := by
  rintro ⟨⟨v, a⟩, y⟩ ⟨j, hj⟩
  change B.perms q j (v, a) = y at hj
  subst y
  obtain ⟨w, hw⟩ := pad h (B.word j) (long j)
  refine ⟨enum.symm (w, lab (B.shuffle j a) - lab a), ?_⟩
  simp [colors, Blueprint.perms, hw, add_sub_cancel]

/-- One state count and a fixed word length work on every sufficiently large
torus. Any ordering of the common palette works. No advice chooses a table. -/
theorem universal_split :
    ∃ (B : Blueprint) (h m₀ : ℕ), ∀ q : ℕ, ∀ [NeZero q], m₀ ≤ q ^ 2 →
    ∀ {s d : ℕ} (lab : B.T ≃ ZMod s) (enum : Fin (d+1) ≃ Words h × ZMod s),
      HardToSeparate (split (colors q lab enum) Set.univ) (2 ^ (2 * q ^ 2)) := by
  classical
  obtain ⟨t, ht, m₀, lower⟩ := blowUp_hard (Fin 17 → Generator)
  let : NeZero t := ⟨ht.ne'⟩
  obtain ⟨B, lift⟩ := exists_blueprint
    (fun w : Fin 17 → Generator => (List.ofFn w).reverse) (Fin t)
  let h := Finset.univ.sup (fun c => (B.word c).length)
  have long (c) : (B.word c).length ≤ h := Finset.le_sup (f := fun j => (B.word j).length)
    (Finset.mem_univ c)
  refine ⟨B, h, m₀, ?_⟩
  intro q nz hq s d lab enum
  have card : Fintype.card (Torus q) = q ^ 2 := by simp [sq]
  have sep := lower (Torus q) _ (expands_walk q) (card.symm ▸ hq)
  rw [card] at sep
  have original := lift q _ sep
  have sub := covers B q long lab enum
  have full : HardToSeparate (unionOfPerms (colors q lab enum)) (2 ^ (2 * q ^ 2)) := by
    rintro C ⟨yes, no⟩
    exact original C ⟨fun X hx => yes X (hx.trans sub), fun X hx => no X (hx.trans sub)⟩
  exact full.split

#print axioms universal_split
end UniversalBlock
