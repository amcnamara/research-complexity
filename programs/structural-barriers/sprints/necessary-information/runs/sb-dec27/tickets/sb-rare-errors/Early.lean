import Exits

/-! Restrict the parent sparse trace count to successful diagonal
executions on the ONE table selected simultaneously for every gate. -/

namespace SoundScan
open PartialRead FullRead Finset
open scoped Classical
noncomputable section
variable {n s L m k : ℕ} {V : Type} [Fintype V] {P : Paths n L s (Addr n) V}

def earlySet (P : Paths n L s (Addr n) V) (k : ℕ) (x : Table n) :=
  univ.filter fun i => P.answer x i = true ∧ P.early k x i

def trace (G : Sound P) (x : Table n) (small : 32*s ≤ 2^(n-k))
    (space : 2^(n-m)+6*n ≤ 2^(n-k))
    (ok : x ∉ failures (allGroups G m) (2^(n-m)) n) :
    SparseTrace n k m 0 L (earlySet P k x) V where
  root := P.root
  stop := P.stop
  rank := P.rank
  lag := P.lag x
  read := P.read
  visit := P.visit x
  p := P.p x
  H := P.H x
  A := fun i => Paths.front (P.A x i) (2*m)
  D := direct G m x
  start := fun i _ => P.start x i
  ranked := fun i _ => P.ranked x i
  beyond := fun i _ => P.beyond x i
  progress := fun i _ => P.progress x i
  seen := fun i hi => P.seen x i (G.live x i (mem_filter.mp hi).2.1)
  range := fun i hi => (P.pivot x i (G.live x i (mem_filter.mp hi).2.1)).1
  holes := fun i _ => (Nat.mul_le_mul_left _ (P.holes x i)).trans small
  few := fun i _ => by simpa using Paths.front_le (P.A x i) (2*m)
  capacity := fun v => (capacity G m x ok v).le.trans space
  next := by
    intro i hi t ht hp low
    obtain ⟨yes,live,near⟩ := (mem_filter.mp hi).2
    obtain ⟨a,ha,ap,pa⟩ := near.resolve_left (not_lt.mpr hp)
    have ta : t ≤ a := by omega
    have tl := ta.trans_lt (ap.trans (P.pivot x i live).1)
    have rt := P.ranked x i _ tl.le ht
    by_cases rich : m ≤ (G.U (P.visit x i t)).card
    · left
      rw [direct,if_pos rich]
      have here : arrive P x i (P.visit x i t) := by
        unfold arrive
        rw [rt]
        exact ⟨tl,ht,rfl⟩
      exact mem_filter.mpr ⟨mem_univ _,⟨here,(P.seen x i live t ht).not.mpr (by omega)⟩,yes⟩
    right
    have short (y) (hy : y ∈ P.A x i) (nxt : ∀ z ∈ P.A x i, t ≤ z → y ≤ z) :
        y ∈ Paths.front (P.A x i) (2*m) := by
      have sub : (P.A x i).filter (· < y) ⊆ (P.A x i).filter (· < t) := by
        intro z hz
        obtain ⟨hz,lt⟩ := mem_filter.mp hz
        exact mem_filter.mpr ⟨hz,lt_of_not_ge fun tz => (not_le.mpr lt) (nxt z hz tz)⟩
      exact mem_filter.mpr
        ⟨hy,lt_of_le_of_lt ((card_le_card sub).trans (G.twice x i t ht tl)) (by omega)⟩
    by_cases addr : t ∈ P.A x i
    · rw [Paths.lag,P.at_address x i t addr,Nat.sub_self,Nat.add_zero]
      exact ⟨short t addr (fun _ _ h => h),by omega⟩
    obtain ⟨lt,_,_,_,last,nxt⟩ := P.segment x i t tl ht addr
    have e := nxt _ ha ta
    have endRank := last.resolve_left (by have := (P.pivot x i live).1; omega)
    rw [Paths.lag,rt,Nat.add_sub_of_le lt.le]
    exact ⟨short _ endRank nxt,e.trans ap.le⟩

theorem early_count (G : Sound P) (x : Table n) (hm : 32 ≤ m) (mn : m ≤ n) (hk : k = m/2)
    (small : 32*s ≤ 2^(n-k)) (space : 2^(n-m)+6*n ≤ 2^(n-k))
    (ok : x ∉ failures (allGroups G m) (2^(n-m)) n)
    (len : L+1 ≤ 2*Fintype.card V) (fill : 2^n ≤ L) :
    m*(earlySet P k x).card ≤ 560*Fintype.card V := by
  simpa using (trace G x small space ok).volume (by omega) hm hk (by omega) len fill

#print axioms early_count
end
end SoundScan
