import Votes

open Finset PairVotes
namespace GradedPairs

-- H ⊆ A ⊆ B ⊆ S. A label is in H if it must be included,
-- and outside S if it must be excluded. The decoder does not know the sets.
abbrev Map := ℕ → ℕ
abbrev Name := ℕ → ℕ → Bool
abbrev Signs := ℕ → ℕ → Bool → Prop

def two (f : Map) (U : Finset ℕ) (b : ℕ) : Prop :=
  ∃ i ∈ U, ∃ j ∈ U, i ≠ j ∧ f i = b ∧ f j = b

def collide (f : Map) (U : Finset ℕ) :=
  U.filter fun i => ((U.erase i).filter (fun j => f j = f i)).Nonempty

theorem mem_collide (f : Map) (U : Finset ℕ) (i : ℕ) :
    i ∈ collide f U ↔ i ∈ U ∧ two f U (f i) := by
  constructor
  · intro hi
    obtain ⟨hu, j, h⟩ := mem_filter.mp hi
    obtain ⟨mem,eq⟩ := mem_filter.mp h
    obtain ⟨ne,hj⟩ := mem_erase.mp mem
    exact ⟨hu,i,hu,j,hj,ne.symm,rfl,eq⟩
  · rintro ⟨hi,j,hj,k,hk,ne,fj,fk⟩
    refine mem_filter.mpr ⟨hi,?_⟩
    by_cases e : j = i
    · subst j
      exact ⟨k,mem_filter.mpr ⟨mem_erase.mpr ⟨ne.symm,hk⟩,fk⟩⟩
    · exact ⟨j,mem_filter.mpr ⟨mem_erase.mpr ⟨e,hj⟩,fj⟩⟩

-- Every reported side of a name must have some witness in A.
-- Two different witnesses force the flag. One need not couple
-- intermediate replies across bits, copies, or the flag.
def named (f : Map) (K : Finset ℕ) (bits : Name)
    (sign : Signs) (flag : ℕ → Prop) (i : ℕ) : Prop :=
  ¬flag (f i) ∧ ∀ t ∈ K, sign (f i) t (bits i t)

theorem genuine (f : Map) (K A : Finset ℕ) (bits : Name)
    (sign : Signs) (flag : ℕ → Prop) (i : ℕ)
    (someBit : K.Nonempty)
    (separate : ∀ j ∈ A, (∀ t ∈ K, bits j t = bits i t) → j = i)
    (possible : ∀ t ∈ K, sign (f i) t (bits i t) →
      ∃ j ∈ A, f j = f i ∧ bits j t = bits i t)
    (detect : two f A (f i) → flag (f i))
    (read : named f K bits sign flag i) : i ∈ A := by
  obtain ⟨t,ht⟩ := someBit
  obtain ⟨j,hj,hf,_⟩ := possible t ht (read.2 t ht)
  have agree : ∀ s ∈ K, bits j s = bits i s := by
    intro s hs
    obtain ⟨k,hk,hg,hb⟩ := possible s hs (read.2 s hs)
    have eq : j = k := by
      by_contra ne
      exact read.1 (detect ⟨j,hj,k,hk,ne,hf,hg⟩)
    exact eq ▸ hb
  exact separate j hj agree ▸ hj

theorem missed (f : Map) (K B : Finset ℕ) (bits : Name)
    (sign : Signs) (flag : ℕ → Prop) (i : ℕ)
    (mem : i ∈ B)
    (sides : ∀ t ∈ K, sign (f i) t (bits i t))
    (pair : flag (f i) → two f B (f i))
    (miss : ¬named f K bits sign flag i) : i ∈ collide f B := by
  have lit : flag (f i) := by
    by_contra off
    exact miss ⟨off,sides⟩
  exact (mem_collide f B i).mpr ⟨mem,pair lit⟩

-- Majority over repeated reports is squeezed by the same two endpoints.
theorem repeat_cell (copies bad yes : Finset ℕ) (lo hi : Prop)
    (few : 2*bad.card < copies.card)
    (on : ∀ x ∈ copies, x ∉ bad → lo → x ∈ yes)
    (off : ∀ x ∈ copies, x ∉ bad → x ∈ yes → hi) :
    (lo → copies.card < 2*(copies ∩ yes).card) ∧
    (copies.card < 2*(copies ∩ yes).card → hi) := by
  constructor
  · intro hlo
    have sub : copies \ bad ⊆ copies ∩ yes := by
      intro x hx
      obtain ⟨hc,hb⟩ := mem_sdiff.mp hx
      exact mem_inter.mpr ⟨hc,on x hc hb hlo⟩
    have := (le_card_sdiff bad copies).trans (card_le_card sub)
    omega
  · intro pass
    by_contra no
    have sub : copies ∩ yes ⊆ bad := by
      intro x hx
      obtain ⟨hc,hy⟩ := mem_inter.mp hx
      by_contra hb
      exact no (off x hc hb hy)
    have := card_le_card sub
    omega

-- One label i. T consists of its different residual positions. Lower
-- and upper conditions on the SAME reports use different supports.
theorem recover (G K H A B S : Finset ℕ)
    (ha : H ⊆ A) (ab : A ⊆ B) (bs : B ⊆ S)
    (f : ℕ → Map) (bits : Name) (sign : ℕ → Signs) (flag : ℕ → ℕ → Prop)
    (i : ℕ) (someBit : K.Nonempty)
    (separate : ∀ j ∈ A, (∀ t ∈ K, bits j t = bits i t) → j = i)
    (sides : ∀ g ∈ G, i ∈ H → ∀ t ∈ K, sign g (f g i) t (bits i t))
    (possible : ∀ g ∈ G, ∀ t ∈ K, sign g (f g i) t (bits i t) →
      ∃ j ∈ A, f g j = f g i ∧ bits j t = bits i t)
    (detect : ∀ g ∈ G, two (f g) A (f g i) → flag g (f g i))
    (pair : ∀ g ∈ G, flag g (f g i) → two (f g) B (f g i))
    (T U bad : Finset ℕ) (P : ℕ → Finset ℕ) (L : ℕ)
    (maps : 0 < G.card) (trials : 0 < T.card)
    (self : ∀ t ∈ T, i ∈ P t)
    (agree : i ∉ S → ∀ g ∈ G, ∀ j ∈ collide (f g) S,
      (T.filter (fun t => j ∈ P t)).card ≤ L)
    (budget : 32*L*(∑ g ∈ G, (collide (f g) S).card) ≤ G.card*T.card)
    (few : 8*bad.card ≤ T.card)
    (on : ∀ t ∈ T, votes G P (fun g => collide (f g) B) t = G.card →
      t ∉ bad → t ∈ U)
    (off : ∀ t ∈ T, t ∈ U → t ∉ bad →
      G.card ≤ 4*votes G P (fun g => collide (f g) S) t) :
    let out := (∃ g ∈ G, named (f g) K bits (sign g) (flag g) i) ∨
      T.card < 2*(T ∩ U).card
    (i ∈ H → out) ∧ (out → i ∈ S) := by
  intro out
  constructor
  · intro high
    by_cases seen : ∃ g ∈ G, named (f g) K bits (sign g) (flag g) i
    · exact Or.inl seen
    have hidden : ∀ g ∈ G, i ∈ collide (f g) B := by
      intro g hg
      exact missed (f g) K B bits (sign g) (flag g) i (ab (ha high))
        (sides g hg high) (pair g hg) (fun hit => seen ⟨g,hg,hit⟩)
    exact Or.inr (includeHidden G T U bad P (fun g => collide (f g) B)
      i self hidden trials few on)
  · rintro (⟨g,hg,read⟩|pass)
    · exact bs (ab (genuine (f g) K A bits (sign g) (flag g) i
        someBit separate (possible g hg) (detect g hg) read))
    · by_contra outS
      have low := (exclude G T U bad P (fun g => collide (f g) S)
        L maps trials (agree outS) budget few off).2
      exact (Nat.lt_asymm pass low)

#print axioms mem_collide
#print axioms genuine
#print axioms missed
#print axioms repeat_cell
#print axioms recover
end GradedPairs
