import Buckets
import Levels

/- The imported proofs are pinned in the reproduction instructions.
   A menu can depend arbitrarily on the entire preceding history. -/
namespace OrderedMenus
open Finset OrderedLevels PortBuckets

abbrev Block (k : ℕ) := Finset (Fin k)
variable {k K : ℕ} {G : Type} [Fintype G]

/-- Labels j describe sets of payloads, not identities of physical gates.
    The gate to label assignment can change with the next block. -/
theorem node (F : Finset (Block k)) (level : ℕ)
    (menu : Fin K → Block k → Prop)
    (mu : Block k → Block k → G → ℝ) (gap : Block k → G → ℕ → ℝ)
    (label : Block k → G → Fin K)
    (repr : ∀ b ∈ F, ∀ i a, 0 < mu b a i ↔ menu (label b i) a)
    (nn : ∀ b ∈ F, ∀ a i, 0 ≤ mu b a i)
    (lex : ∀ b ∈ F, ∀ i j, (∀ l, l < j → gap b i l = 0) → 0 ≤ gap b i j)
    (earlier : ∀ b ∈ F, ∀ a j, j < level → ∑ i, mu b a i * gap b i j = 0)
    (now : ∀ b ∈ F, ∀ a,
      (a ∩ b).card ≠ 1 ↔ 0 < ∑ i, mu b a i * gap b i level) :
    HasCover F K := by
  refine ⟨menu, fun t b => ∃ i, label b i = t ∧ first (gap b i) level, ?_⟩
  intro a b hb
  rw [now b hb a, earliest (mu b a) (gap b) level (nn b hb a) (lex b hb) (earlier b hb a)]
  constructor
  · rintro ⟨i,hi,firsti⟩
    exact ⟨label b i, (repr b hb i a).mp hi, i, rfl, firsti⟩
  · rintro ⟨t,ht,i,eq,firsti⟩
    subst t
    exact ⟨i, (repr b hb i a).mpr ht, firsti⟩

def cap (k K : ℕ) :=
  (univ.filter (fun s : Block k => 3^s.card ≤ K * 2^s.card)).card

theorem branch {F : Finset (Block k)} (h : HasCover F K) : F.card ≤ cap k K := by
  apply (card_le_card_shatterer _).trans
  apply card_le_card
  intro s hs
  exact mem_filter.mpr ⟨mem_univ _, shattered h (mem_shatterer.mp hs)⟩

abbrev Prefix (k : ℕ) := List (Block k)

def leaves (next : Prefix k → Finset (Block k)) : ℕ → Prefix k → Finset (Prefix k)
  | 0, h => {h}
  | n+1, h => (next h).biUnion (fun b => leaves next n (b::h))

theorem perMenu (next : Prefix k → Finset (Block k))
    (h : ∀ t, HasCover (next t) K) (n : ℕ) (t : Prefix k) :
    (leaves next n t).card ≤ (cap k K)^n := by
  induction n generalizing t with
  | zero => simp [leaves]
  | succ n ih =>
    rw [leaves, pow_succ']
    refine card_biUnion_le.trans ?_
    calc
      _ ≤ ∑ _b ∈ next t, (cap k K)^n := sum_le_sum (fun b _ => ih (b::t))
      _ = (next t).card * (cap k K)^n := by simp
      _ ≤ _ := Nat.mul_le_mul_right _ (branch (h t))

theorem combined {m n : ℕ} (trees : Fin m → Prefix k → Finset (Block k))
    (h : ∀ i t, HasCover (trees i t) K) (histories : Finset (Prefix k))
    (cov : ∀ w ∈ histories, ∃ i, w ∈ leaves (trees i) n []) :
    histories.card ≤ m * (cap k K)^n := by
  have hs : histories ⊆ univ.biUnion (fun i => leaves (trees i) n []) := by
    intro w hw
    obtain ⟨i,hi⟩ := cov w hw
    exact mem_biUnion.mpr ⟨i,mem_univ _,hi⟩
  refine ((card_le_card hs).trans card_biUnion_le).trans ?_
  simpa using sum_le_sum (s := (univ : Finset (Fin m)))
    (fun i _ => perMenu (trees i) (h i) n [])

#print axioms node
#print axioms branch
#print axioms perMenu
#print axioms combined
end OrderedMenus
